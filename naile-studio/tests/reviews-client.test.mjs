import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { runInNewContext } from "node:vm";

const source = readFileSync(
  new URL("../assets/js/main.js", import.meta.url),
  "utf8",
);

function element() {
  return {
    children: [],
    dataset: {},
    listeners: {},
    append(...items) {
      this.children.push(...items);
    },
    setAttribute(key, value) {
      this[key] = value;
    },
    addEventListener(type, fn) {
      this.listeners[type] = fn;
    },
    setCustomValidity() {},
    reportValidity() {
      return true;
    },
  };
}

function runPage(elements, fetchMock, values = {}) {
  const document = {
    documentElement: { lang: "ru" },
    querySelector: (selector) => elements[selector] ?? null,
    querySelectorAll: () => [],
    createElement: () => element(),
    addEventListener() {},
  };
  const navigations = [];
  const window = {
    addEventListener() {},
    matchMedia: () => ({ matches: true }),
    location: {
      assign(url) {
        navigations.push(url);
      },
    },
    scrollY: 0,
  };
  runInNewContext(source, {
    document,
    window,
    fetch: fetchMock,
    FormData: class {
      get(key) {
        return values[key] ?? null;
      }
    },
    Date,
    Intl,
    URLSearchParams,
    location: { search: "" },
  });
  return { navigations };
}

test("About page loads shared reviews and uses text nodes for untrusted content", async () => {
  const list = element();
  list.dataset.ratingSuffix = "из 5";
  const status = element();
  status.dataset.error = "Недоступно";
  const returned = {
    id: "abc",
    name: "Клиент <script>",
    rating: 4,
    text: "Красивые ногти <img src=x onerror=alert(1)>",
    createdAt: "2026-12-15T10:00:00Z",
  };
  runPage({ "#live-reviews": list, "#reviews-status": status }, async (url) => {
    assert.equal(url, "/api/reviews");
    return { ok: true, json: async () => ({ reviews: [returned] }) };
  });
  await new Promise(setImmediate);
  assert.equal(status.hidden, true);
  assert.equal(list.children.length, 1);
  const [stars, message, author] = list.children[0].children;
  assert.equal(stars.textContent, "★★★★☆");
  assert.equal(message.textContent, returned.text);
  assert.equal(author.children[0].textContent, returned.name);
});

test("Contact form sends a public review to the API and redirects to About only after success", async () => {
  const name = element();
  const text = element();
  const submit = element();
  const status = element();
  const form = element();
  form.dataset.successUrl = "../about/#reviews";
  const stars = element();
  const output = element();
  output.dataset = { suffix: "из 5", placeholder: "Выбери оценку" };
  const ratings = [1, 2, 3, 4, 5].map((value) => {
    const option = element();
    option.classList = { toggle() {} };
    return {
      value: String(value),
      checked: value === 5,
      addEventListener() {},
      closest: () => option,
    };
  });
  form.querySelector = (selector) =>
    ({
      ".review-stars": stars,
      "#review-rating-value": output,
      'button[type="submit"]': submit,
      "#review-form-status": status,
    })[selector] ?? null;
  form.querySelectorAll = () => ratings;
  const pageTranslations = element();
  pageTranslations.textContent = JSON.stringify({
    reviewSubmitting: "Публикуем…",
    reviewSendError: "Ошибка!",
  });
  let recorded;
  const { navigations } = runPage(
    {
      "#review-form": form,
      "#review-name": name,
      "#review-text": text,
      "#page-translations": pageTranslations,
    },
    async (url, options) => {
      assert.equal(url, "/api/reviews");
      assert.equal(options.method, "POST");
      recorded = JSON.parse(options.body);
      return { ok: true, json: async () => ({ review: { id: "saved" } }) };
    },
    {
      name: "Мария",
      rating: "5",
      review: "Прекрасный маникюр!",
      publish: "yes",
    },
  );
  await form.listeners.submit({ preventDefault() {} });
  assert.deepEqual(recorded, {
    name: "Мария",
    rating: 5,
    text: "Прекрасный маникюр!",
    publish: true,
    website: "",
  });
  assert.deepEqual(navigations, ["../about/#reviews"]);
});

test("failed API call leaves the review in the form and shows an error", async () => {
  const form = element();
  const submit = element();
  const status = element();
  const stars = element();
  const output = element();
  output.dataset = { suffix: "из 5", placeholder: "Оценка" };
  const radios = [1, 2, 3, 4, 5].map((rating) => {
    const label = element();
    label.classList = { toggle() {} };
    return {
      value: String(rating),
      checked: rating === 3,
      addEventListener() {},
      closest: () => label,
    };
  });
  form.querySelector = (selector) =>
    ({
      ".review-stars": stars,
      "#review-rating-value": output,
      'button[type="submit"]': submit,
      "#review-form-status": status,
    })[selector] ?? null;
  form.querySelectorAll = () => radios;
  const translations = element();
  translations.textContent = JSON.stringify({ reviewSendError: "Нет связи" });
  const { navigations } = runPage(
    {
      "#page-translations": translations,
      "#review-form": form,
      "#review-name": element(),
      "#review-text": element(),
    },
    async () => {
      throw new Error("Offline");
    },
    { name: "Мария", rating: "3", review: "Удобный салон", publish: "yes" },
  );
  await form.listeners.submit({ preventDefault() {} });
  assert.equal(status.textContent, "Нет связи");
  assert.equal(submit.disabled, false);
  assert.equal(navigations.length, 0);
});
