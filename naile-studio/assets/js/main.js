(() => {
  "use strict";
  const $ = (s, root = document) => root.querySelector(s);
  const $$ = (s, root = document) => [...root.querySelectorAll(s)];
  const header = $("#header");
  const menuButton = $("#mobile-toggle");
  const menu = $("#mobile-panel");
  const translations = (() => {
    try {
      return JSON.parse($("#page-translations")?.textContent || "{}");
    } catch {
      return {};
    }
  })();
  const studioWhatsappUrl = (message) => {
    const number = String(window.NAILE_CONFIG?.whatsappNumber || "").replace(
      /\D/g,
      "",
    );
    return `https://wa.me/${number}?text=${encodeURIComponent(message)}`;
  };

  // Sticky header and accessible mobile navigation.
  const adjustMenu = () => {
    if (header && menu)
      menu.style.setProperty(
        "--menu-top",
        `${Math.round(header.getBoundingClientRect().bottom)}px`,
      );
  };
  const setMenu = (open) => {
    if (!menu || !menuButton) return;
    menu.classList.toggle("open", open);
    menu.inert = !open;
    menuButton.setAttribute("aria-expanded", String(open));
    menuButton.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    document.body.classList.toggle("locked", open);
    adjustMenu();
  };
  menuButton?.addEventListener("click", () =>
    setMenu(!menu.classList.contains("open")),
  );
  $$(".mobile-nav a, .mobile-langs a").forEach((link) =>
    link.addEventListener("click", () => setMenu(false)),
  );
  const updateScroll = () => {
    header?.classList.toggle("scrolled", window.scrollY > 8);
    adjustMenu();
  };
  window.addEventListener("scroll", updateScroll, { passive: true });
  window.addEventListener("resize", () => {
    if (window.innerWidth > 860) setMenu(false);
    adjustMenu();
  });
  updateScroll();
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && menu?.classList.contains("open")) {
      setMenu(false);
      menuButton?.focus();
    }
  });

  // Motion-safe reveal animations.
  const reveals = $$(".reveal");
  if (
    "IntersectionObserver" in window &&
    !window.matchMedia("(prefers-reduced-motion: reduce)").matches
  ) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("in-view");
          observer.unobserve(entry.target);
        });
      },
      { rootMargin: "0px 0px -30px 0px", threshold: 0.04 },
    );
    reveals.forEach((el) => observer.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("in-view"));
  }

  // Page-local content filters (these do not turn the website into an SPA).
  $$("[data-filter-group]").forEach((group) => {
    const buttons = $$("[data-filter]", group);
    const items =
      group.dataset.filterGroup === "gallery"
        ? $$(".work-card")
        : $$(".price-card");
    buttons.forEach((button) =>
      button.addEventListener("click", () => {
        const filter = button.dataset.filter;
        buttons.forEach((b) =>
          b.setAttribute("aria-pressed", String(b === button)),
        );
        items.forEach((item) => {
          item.hidden = filter !== "all" && item.dataset.category !== filter;
        });
      }),
    );
  });

  // FAQ accordion: aria-expanded and visual state always stay in sync.
  $$(".faq-item").forEach((item) => {
    const button = $(".faq-q", item);
    button?.addEventListener("click", () => {
      const open = !item.classList.contains("open");
      item.classList.toggle("open", open);
      button.setAttribute("aria-expanded", String(open));
    });
  });

  // Accessible gallery lightbox with keyboard navigation.
  const lightbox = $("#lightbox");
  if (lightbox) {
    const cards = $$("[data-lightbox]");
    const largeImage = $("img", lightbox);
    const caption = $(".lightbox-caption", lightbox);
    const close = $(".lightbox-close", lightbox);
    let active = 0;
    let previousFocus = null;
    const visibleCards = () => cards.filter((card) => !card.hidden);
    const show = (card) => {
      largeImage.src = card.dataset.photo;
      largeImage.alt = card.dataset.caption || "";
      caption.textContent = card.dataset.caption || "";
    };
    const open = (card) => {
      previousFocus = document.activeElement;
      active = visibleCards().indexOf(card);
      if (active < 0) return;
      show(card);
      lightbox.classList.add("show");
      document.body.classList.add("locked");
      close.focus();
    };
    const hide = () => {
      lightbox.classList.remove("show");
      document.body.classList.remove("locked");
      largeImage.removeAttribute("src");
      previousFocus?.focus();
    };
    const go = (step) => {
      const items = visibleCards();
      if (!items.length) return;
      active = (active + step + items.length) % items.length;
      show(items[active]);
    };
    cards.forEach((card) => card.addEventListener("click", () => open(card)));
    close.addEventListener("click", hide);
    $(".prev", lightbox).addEventListener("click", () => go(-1));
    $(".next", lightbox).addEventListener("click", () => go(1));
    lightbox.addEventListener("click", (e) => {
      if (e.target === lightbox) hide();
    });
    document.addEventListener("keydown", (e) => {
      if (!lightbox.classList.contains("show")) return;
      if (e.key === "Escape") {
        e.preventDefault();
        hide();
      }
      if (e.key === "ArrowRight") {
        e.preventDefault();
        go(1);
      }
      if (e.key === "ArrowLeft") {
        e.preventDefault();
        go(-1);
      }
      if (e.key === "Tab") {
        const focusables = $$(".lightbox-close, .lightbox-arrow", lightbox);
        const i = focusables.indexOf(document.activeElement);
        if (e.shiftKey && i <= 0) {
          e.preventDefault();
          focusables[focusables.length - 1].focus();
        } else if (!e.shiftKey && i === focusables.length - 1) {
          e.preventDefault();
          focusables[0].focus();
        }
      }
    });
  }

  // Booking: validate fields, localize the message and open WhatsApp directly.
  const booking = $("#booking-form");
  if (booking) {
    const dateField = $("#date");
    const today = new Date();
    dateField.min = [
      today.getFullYear(),
      String(today.getMonth() + 1).padStart(2, "0"),
      String(today.getDate()).padStart(2, "0"),
    ].join("-");
    const selected = new URLSearchParams(location.search).get("service");
    if (
      selected !== null &&
      /^(0|[1-9]\d*)$/.test(selected) &&
      Number(selected) < $("#service").options.length - 1
    )
      $("#service").value = selected;
    const lang = document.documentElement.lang || "ru";
    const formatDate = (input) => {
      const [year, month, day] = input.split("-").map(Number);
      if (lang !== "en")
        return `${String(day).padStart(2, "0")}.${String(month).padStart(2, "0")}.${year}`;
      return new Intl.DateTimeFormat("en-US", {
        year: "numeric",
        month: "long",
        day: "numeric",
        timeZone: "UTC",
      }).format(new Date(Date.UTC(year, month - 1, day)));
    };
    booking.addEventListener("submit", (event) => {
      event.preventDefault();
      if (!booking.reportValidity()) return;
      const data = new FormData(booking);
      const phone = String(data.get("phone") || "").trim();
      if (phone.replace(/\D/g, "").length < 7) {
        $("#phone").setCustomValidity(
          translations.phoneError || "Please enter a valid phone number",
        );
        $("#phone").reportValidity();
        return;
      }
      const index = Number(data.get("service"));
      const variables = {
        name: String(data.get("name") || "").trim(),
        service:
          translations.serviceNames?.[index] ||
          $("#service").selectedOptions[0].textContent.trim(),
        date: formatDate(String(data.get("date"))),
        time: String(data.get("time")),
      };
      const template =
        translations.messageTemplate ||
        "Hello! My name is {name}, and I would like to book {service} on {date} at {time}.";
      let message = template.replace(
        /\{(name|service|date|time)\}/g,
        (_, key) => variables[key],
      );
      message += `\n\n${translations.messagePhoneLabel || "Phone"}: ${phone}`;
      const note = String(data.get("comment") || "").trim();
      if (note)
        message += `\n${translations.messageNoteLabel || "Notes"}: ${note}`;
      window.location.assign(studioWhatsappUrl(message));
    });
    $("#phone").addEventListener("input", (event) =>
      event.currentTarget.setCustomValidity(""),
    );
  }

  // Live public reviews are fetched from the same server as the website.
  const reviewsList = $("#live-reviews");
  if (reviewsList) {
    const reviewsStatus = $("#reviews-status");
    const displayReview = (review) => {
      if (
        !review ||
        typeof review.name !== "string" ||
        typeof review.text !== "string" ||
        !Number.isInteger(review.rating) ||
        review.rating < 1 ||
        review.rating > 5
      )
        return;
      const card = document.createElement("blockquote");
      card.className = "review-card";
      const stars = document.createElement("span");
      stars.className = "review-card-stars";
      stars.textContent =
        "★".repeat(review.rating) + "☆".repeat(5 - review.rating);
      stars.setAttribute(
        "aria-label",
        `${review.rating} ${reviewsList.dataset.ratingSuffix}`,
      );
      const message = document.createElement("p");
      message.textContent = review.text;
      const author = document.createElement("footer");
      author.className = "review-author";
      const name = document.createElement("span");
      name.textContent = review.name;
      author.append(name);
      const date = new Date(review.createdAt);
      if (!Number.isNaN(date.getTime())) {
        const dateLabel = document.createElement("span");
        dateLabel.className = "review-date";
        dateLabel.textContent = new Intl.DateTimeFormat(
          document.documentElement.lang || "ru",
          { year: "numeric", month: "short", day: "numeric" },
        ).format(date);
        author.append(dateLabel);
      }
      card.append(stars, message, author);
      reviewsList.append(card);
    };
    fetch("/api/reviews", {
      cache: "no-store",
      headers: { Accept: "application/json" },
    })
      .then((response) => {
        if (!response.ok) throw new Error("Cannot load reviews");
        return response.json();
      })
      .then((result) => {
        if (!Array.isArray(result.reviews)) throw new Error("Invalid reviews");
        result.reviews.forEach(displayReview);
        reviewsStatus.hidden = true;
      })
      .catch(() => {
        reviewsStatus.textContent = reviewsStatus.dataset.error;
      });
  }

  // Submissions are stored by the public reviews API before redirecting.
  const reviewForm = $("#review-form");
  if (reviewForm) {
    const reviewName = $("#review-name");
    const reviewText = $("#review-text");
    const reviewStars = $(".review-stars", reviewForm);
    const ratingOptions = $$('input[name="rating"]', reviewForm);
    const ratingOutput = $("#review-rating-value", reviewForm);
    if (reviewStars && ratingOutput && ratingOptions.length === 5) {
      const paintRating = (preview = null) => {
        const selected = ratingOptions.find((input) => input.checked);
        const rating = selected ? Number(selected.value) : 0;
        const highlighted = preview ?? rating;
        ratingOptions.forEach((input, index) => {
          input
            .closest(".review-star-option")
            .classList.toggle("is-active", index < highlighted);
        });
        ratingOutput.textContent = rating
          ? `${rating} ${ratingOutput.dataset.suffix}`
          : ratingOutput.dataset.placeholder;
      };

      ratingOptions.forEach((input) => {
        input.addEventListener("change", () => paintRating());
        input.addEventListener("focus", () => paintRating(Number(input.value)));
        input.addEventListener("blur", () => paintRating());
        input
          .closest(".review-star-option")
          .addEventListener("pointerenter", (event) => {
            if (event.pointerType !== "touch") {
              paintRating(Number(input.value));
            }
          });
      });
      reviewStars.addEventListener("pointerleave", () => paintRating());
      paintRating();
    }
    [reviewName, reviewText].forEach((field) =>
      field.addEventListener("input", () => field.setCustomValidity("")),
    );
    reviewForm.addEventListener("submit", async (event) => {
      event.preventDefault();
      if (!reviewForm.reportValidity()) return;
      const data = new FormData(reviewForm);
      const name = String(data.get("name") || "").trim();
      const rating = Number(data.get("rating"));
      const review = String(data.get("review") || "").trim();
      if (name.length < 2) {
        reviewName.setCustomValidity(
          translations.reviewNameError || "Enter your name.",
        );
        reviewName.reportValidity();
        return;
      }
      if (review.length < 10) {
        reviewText.setCustomValidity(
          translations.reviewTextError || "Please write a longer review.",
        );
        reviewText.reportValidity();
        return;
      }
      if (!Number.isInteger(rating) || rating < 1 || rating > 5) return;
      const publish = data.get("publish") === "yes";
      if (!publish) return;
      const submitButton = $('button[type="submit"]', reviewForm);
      const status = $("#review-form-status", reviewForm);
      submitButton.disabled = true;
      status.textContent =
        translations.reviewSubmitting || "Publishing review…";
      try {
        const response = await fetch("/api/reviews", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            name,
            rating,
            text: review,
            publish,
            website: String(data.get("website") || ""),
          }),
        });
        if (!response.ok) throw new Error("Review was not saved");
        const result = await response.json();
        if (!result.review?.id) throw new Error("Invalid save response");
        window.location.assign(reviewForm.dataset.successUrl);
      } catch {
        status.textContent =
          translations.reviewSendError ||
          "Could not publish your review. Please try again.";
        submitButton.disabled = false;
      }
    });
  }

  // Avoid obscuring footer content on mobile.
  const mobileBooking = $(".mobile-booking");
  if (mobileBooking && "IntersectionObserver" in window) {
    const footerObserver = new IntersectionObserver((entries) => {
      mobileBooking.classList.toggle("offscreen", entries[0].isIntersecting);
    });
    const footer = $(".footer");
    if (footer) footerObserver.observe(footer);
  }

  $$("[data-scroll-top]").forEach((button) =>
    button.addEventListener("click", () =>
      window.scrollTo({
        top: 0,
        behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches
          ? "instant"
          : "smooth",
      }),
    ),
  );
})();
