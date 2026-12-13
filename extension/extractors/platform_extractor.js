window.CPExtractor = {
  getPlatform() {
    const host = window.location.hostname;
    if (host.includes("leetcode.com")) return "LeetCode";
    if (host.includes("codeforces.com")) return "Codeforces";
    if (host.includes("codechef.com")) return "CodeChef";
    return "Unknown";
  },

  getSessionId() {
    const cleanPath = window.location.pathname.replace(/[^a-zA-Z0-9]/g, "_");
    return `${this.getPlatform().toLowerCase()}_${cleanPath}`;
  },

  extractProblem() {
    const platform = this.getPlatform();
    let title = document.title;
    let description = "";
    let user_code = "";
    let language = "C++";

    if (platform === "LeetCode") {
      const titleEl = document.querySelector('[data-cy="question-title"], a[href*="/problems/"]');
      if (titleEl) title = titleEl.innerText.trim();

      const descEl = document.querySelector('[data-track-load="description_content"], .elfjS');
      if (descEl) description = descEl.innerText.trim();

      const codeLines = document.querySelectorAll(".view-lines .view-line");
      if (codeLines.length > 0) {
        user_code = Array.from(codeLines).map((l) => l.innerText).join("\n");
      }
    } else if (platform === "Codeforces") {
      const titleEl = document.querySelector(".problem-statement .header .title");
      if (titleEl) title = titleEl.innerText.trim();

      const descEl = document.querySelector(".problem-statement");
      if (descEl) description = descEl.innerText.trim();
    } else if (platform === "CodeChef") {
      const titleEl = document.querySelector("h1, ._problemTitle_1e02b_1");
      if (titleEl) title = titleEl.innerText.trim();

      const descEl = document.querySelector("#problem-statement, .problem-statement");
      if (descEl) description = descEl.innerText.trim();
    }

    return {
      platform,
      title,
      description: description || "Problem statement not detected automatically.",
      user_code,
      language,
    };
  },
};
