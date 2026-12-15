import { getStore } from "@netlify/blobs";
import { createReviewsHandler } from "../../server/reviews-handler.mjs";

export const config = {
  path: "/api/reviews",
  rateLimit: {
    windowLimit: 30,
    windowSize: 60,
    aggregateBy: ["ip", "domain"],
  },
};

export default createReviewsHandler(getStore);
