const CACHE = "skillsprint-static-v12";
const CORE = ["./", "./index.html", "./criteria.html", "./syllabus.html", "./practice.html", "./mock.html", "./part-b.html", "./study-plans.html", "./progress.html", "./blog.html", "./about.html", "./contact.html", "./privacy.html", "./terms.html", "./disclaimer.html", "./ads-readiness.html", "./course-programming-fundamentals.html", "./course-object-oriented-programming.html", "./course-database-systems.html", "./course-data-structures.html", "./course-information-security.html", "./course-artificial-intelligence.html", "./course-computer-networks.html", "./course-software-engineering.html", "./course-operating-systems.html", "./course-analysis-of-algorithms.html", "./course-theory-of-automata-and-formal-languages.html", "./course-computer-architecture.html", "./course-parallel-and-distributed-computing.html", "./course-software-construction-and-development.html", "./course-software-quality-engineering.html", "./course-software-requirement-engineering.html", "./course-machine-learning.html", "./course-artificial-neural-networks-and-deep-learning.html", "./course-natural-language-processing.html", "./course-data-mining.html", "./course-data-visualization.html", "./course-big-data-analytics.html", "./course-network-security.html", "./course-secure-software-design-and-development.html", "./course-digital-forensics.html", "./course-evolutionary-biology.html", "./course-introduction-to-bioinformatics-and-computational-biology.html", "./course-fundamentals-of-genetics.html", "./course-system-analysis.html", "./course-enterprise-resource-planning-systems.html", "./course-management-of-information-systems.html", "./course-mobile-multimedia.html", "./course-game-design-and-development.html", "./course-video-production-techniques.html", "./course-web-technologies.html", "./course-database-administration-and-management.html", "./course-system-and-network-administration.html", "./course-digital-logic-design.html", "./course-signals-and-systems.html", "./checklist-CS.html", "./checklist-SE.html", "./checklist-AI.html", "./checklist-DS.html", "./checklist-CY.html", "./checklist-BI.html", "./checklist-ISY.html", "./checklist-MG.html", "./checklist-IT.html", "./checklist-CE.html", "./article-active-recall-for-computing.html", "./article-how-to-review-mcq-errors.html", "./article-spaced-practice-under-time.html", "./article-designing-clear-prompts.html", "./article-understanding-exam-details.html", "./assets/css/site.css", "./assets/js/app.js", "./assets/js/ads-config.js", "./assets/data/courses.json", "./assets/data/part-b-scenarios.json", "./manifest.webmanifest", "./favicon.svg"];
    self.addEventListener("install", event => event.waitUntil(caches.open(CACHE).then(cache =>
      cache.addAll(CORE.map(path => new Request(new URL(path, self.registration.scope), { cache: "reload" })))
    ).then(() => self.skipWaiting())));
self.addEventListener("activate", event => event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(key => key !== CACHE).map(key => caches.delete(key)))).then(() => self.clients.claim())));
self.addEventListener("fetch", event => {
  const url = new URL(event.request.url);
  if (event.request.method !== "GET" || url.origin !== self.location.origin) return;
  const cacheRequest = event.request.mode === "navigate" ? new Request(url.origin + url.pathname) : event.request;
      event.respondWith((async () => {
        const cached = await caches.match(cacheRequest);
        try {
          const response = await fetch(event.request, { cache: "no-cache" });
          if (response.ok && (event.request.mode === "navigate" || url.pathname.includes("/assets/"))) {
            const cache = await caches.open(CACHE);
            await cache.put(cacheRequest, response.clone());
          }
          return response;
        } catch (error) {
          if (cached) return cached;
          throw error;
        }
      })());
});
