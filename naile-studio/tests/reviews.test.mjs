import assert from "node:assert/strict";
import { test } from "node:test";
import { createReviewsHandler } from "../server/reviews-handler.mjs";

function fakeStore() {
  const data = new Map();
  return {
    data,
    list: async ({ prefix }) => ({
      blobs: [...data.keys()]
        .filter((key) => key.startsWith(prefix))
        .map((key) => ({ key })),
    }),
    get: async (key) => data.get(key) ?? null,
    setJSON: async (key, review) => {
      data.set(key, structuredClone(review));
    },
  };
}

function send(handler, review, options = {}) {
  return handler(
    new Request("https://studio.example/api/reviews", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Origin: "https://studio.example",
        ...options.headers,
      },
      body: JSON.stringify(review),
    }),
  );
}

const review = {
  name: "  Мария  ",
  rating: 4,
  text: "  Маникюр сделан очень аккуратно ❤️  ",
  publish: true,
};

test("new reviews are available to other visitors immediately and persist across handlers", async () => {
  const store = fakeStore();
  const handler = createReviewsHandler(() => store);
  const saved = await send(handler, review);
  assert.equal(saved.status, 201);
  const { review: savedReview } = await saved.json();
  assert.equal(savedReview.name, "Мария");
  assert.equal(savedReview.rating, 4);
  assert.equal(savedReview.text, "Маникюр сделан очень аккуратно ❤️");
  assert.ok(savedReview.id);
  assert.ok(!("publish" in savedReview));

  const otherVisitor = createReviewsHandler(() => store);
  const loaded = await otherVisitor(
    new Request("https://studio.example/api/reviews"),
  );
  assert.equal(loaded.status, 200);
  assert.deepEqual((await loaded.json()).reviews, [savedReview]);
  assert.equal(loaded.headers.get("Cache-Control"), "no-store");
});

test("bad ratings, missing consent, invalid lengths and wrong origins are rejected", async () => {
  const store = fakeStore();
  const handler = createReviewsHandler(() => store);
  for (const change of [
    { rating: 0 },
    { rating: 6 },
    { rating: 1.5 },
    { publish: false },
    { name: " " },
    { text: "too short" },
    { website: "spam.example" },
  ]) {
    const response = await send(handler, { ...review, ...change });
    assert.equal(response.status, 422);
  }
  const foreignOrigin = await send(handler, review, {
    headers: { Origin: "https://foreign.example" },
  });
  assert.equal(foreignOrigin.status, 403);
  assert.equal(store.data.size, 0);
});

test("invalid JSON, oversized input, storage failures and unsupported methods are handled", async () => {
  const store = fakeStore();
  const handler = createReviewsHandler(() => store);
  assert.equal(
    (
      await handler(
        new Request("https://studio.example/api/reviews", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: "{",
        }),
      )
    ).status,
    400,
  );
  assert.equal(
    (
      await send(handler, {
        ...review,
        text: "A".repeat(7000),
      })
    ).status,
    413,
  );
  assert.equal(
    (
      await handler(
        new Request("https://studio.example/api/reviews", {
          method: "DELETE",
        }),
      )
    ).status,
    405,
  );
  const broken = createReviewsHandler(() => {
    throw new Error("storage offline");
  });
  const oldLog = console.error;
  console.error = () => {};
  try {
    assert.equal((await send(broken, review)).status, 503);
  } finally {
    console.error = oldLog;
  }
});
