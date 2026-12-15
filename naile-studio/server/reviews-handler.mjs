import { randomUUID } from "node:crypto";

const MAX_LIST_SIZE = 80;
const MAX_REQUEST_BYTES = 6000;

function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store",
      "X-Content-Type-Options": "nosniff",
    },
  });
}

function validLength(text, min, max) {
  return (
    typeof text === "string" &&
    [...text.trim()].length >= min &&
    [...text.trim()].length <= max
  );
}

function publicReview(record) {
  return {
    id: record.id,
    name: record.name,
    rating: record.rating,
    text: record.text,
    createdAt: record.createdAt,
  };
}

// The injected store factory makes the API testable without Netlify credentials.
export function createReviewsHandler(getStore) {
  return async function reviewsHandler(request) {
    if (request.method !== "GET" && request.method !== "POST") {
      return json({ error: "Method not allowed" }, 405);
    }

    if (request.method === "POST") {
      const origin = request.headers.get("Origin");
      if (origin && origin !== new URL(request.url).origin) {
        return json({ error: "Forbidden origin" }, 403);
      }
      if (
        !request.headers.get("Content-Type")?.startsWith("application/json")
      ) {
        return json({ error: "Expected JSON" }, 415);
      }
      if (Number(request.headers.get("Content-Length")) > MAX_REQUEST_BYTES) {
        return json({ error: "Review is too large" }, 413);
      }
    }

    try {
      const store = getStore({
        name: "naile-studio-reviews",
        consistency: "strong",
      });
      if (request.method === "GET") {
        const result = await store.list({ prefix: "reviews/" });
        const keys = result.blobs
          .map(({ key }) => key)
          .sort()
          .reverse()
          .slice(0, MAX_LIST_SIZE);
        const records = await Promise.all(
          keys.map((key) => store.get(key, { type: "json" })),
        );
        return json({
          reviews: records.filter(Boolean).map(publicReview),
        });
      }

      const raw = await request.text();
      if (new TextEncoder().encode(raw).length > MAX_REQUEST_BYTES) {
        return json({ error: "Review is too large" }, 413);
      }
      let input;
      try {
        input = JSON.parse(raw);
      } catch {
        return json({ error: "Invalid JSON" }, 400);
      }

      if (
        !input ||
        !validLength(input.name, 2, 80) ||
        !validLength(input.text, 10, 1000) ||
        !Number.isInteger(input.rating) ||
        input.rating < 1 ||
        input.rating > 5 ||
        input.publish !== true
      ) {
        return json(
          { error: "Invalid review fields or publication consent" },
          422,
        );
      }
      // An invisible honeypot helps reject basic automated spam.
      if (input.website) {
        return json({ error: "Invalid submission" }, 422);
      }
      const record = {
        id: randomUUID(),
        name: input.name.trim(),
        rating: input.rating,
        text: input.text.trim(),
        createdAt: new Date().toISOString(),
      };
      const key = `reviews/${Date.now().toString().padStart(13, "0")}-${record.id}`;
      await store.setJSON(key, record);
      return json({ review: publicReview(record) }, 201);
    } catch (error) {
      console.error("Failed to save or read reviews", error);
      return json({ error: "Reviews are temporarily unavailable" }, 503);
    }
  };
}
