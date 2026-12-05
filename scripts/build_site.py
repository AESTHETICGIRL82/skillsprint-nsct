"""Generate the static SkillSprint NSCT preparation site and Phase 2 sample banks."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE_URL = "https://aestheticgirl82.github.io/skillsprint-nsct"

CORE = [
    ("programming-fundamentals", "Programming Fundamentals", "Core"),
    ("object-oriented-programming", "Object Oriented Programming", "Core"),
    ("database-systems", "Database Systems", "Core"),
    ("data-structures", "Data Structures", "Core"),
    ("information-security", "Information Security", "Core"),
    ("artificial-intelligence", "Artificial Intelligence", "Core"),
    ("computer-networks", "Computer Networks", "Core"),
    ("software-engineering", "Software Engineering", "Core"),
    ("operating-systems", "Operating Systems", "Core"),
    ("analysis-of-algorithms", "Analysis of Algorithms", "Core"),
]
PROGRAMS = {
    "CS": [
        ("theory-of-automata-and-formal-languages", "Theory of Automata & Formal Languages"),
        ("computer-architecture", "Computer Architecture"),
        ("parallel-and-distributed-computing", "Parallel & Distributed Computing"),
    ],
    "SE": [
        ("software-construction-and-development", "Software Construction & Development"),
        ("software-quality-engineering", "Software Quality Engineering"),
        ("software-requirement-engineering", "Software Requirement Engineering"),
    ],
    "AI": [
        ("machine-learning", "Machine Learning"),
        ("artificial-neural-networks-and-deep-learning", "Artificial Neural Networks & Deep Learning"),
        ("natural-language-processing", "Natural Language Processing"),
    ],
    "DS": [
        ("data-mining", "Data Mining"),
        ("data-visualization", "Data Visualization"),
        ("big-data-analytics", "Big Data Analytics"),
    ],
    "CY": [
        ("network-security", "Network Security"),
        ("secure-software-design-and-development", "Secure Software Design & Development"),
        ("digital-forensics", "Digital Forensics"),
    ],
    "BI": [
        ("evolutionary-biology", "Evolutionary Biology"),
        ("introduction-to-bioinformatics-and-computational-biology", "Intro to Bioinformatics & Computational Biology"),
        ("fundamentals-of-genetics", "Fundamentals of Genetics"),
    ],
    "ISY": [
        ("system-analysis", "System Analysis"),
        ("enterprise-resource-planning-systems", "Enterprise Resource Planning Systems"),
        ("management-of-information-systems", "Management of Information Systems"),
    ],
    "MG": [
        ("mobile-multimedia", "Mobile Multimedia"),
        ("game-design-and-development", "Game Design & Development"),
        ("video-production-techniques", "Video Production Techniques"),
    ],
    "IT": [
        ("web-technologies", "Web Technologies"),
        ("database-administration-and-management", "DB Administration & Management"),
        ("system-and-network-administration", "System & Network Administration"),
    ],
    "CE": [
        ("digital-logic-design", "Digital Logic Design"),
        ("computer-architecture", "Computer Architecture"),
        ("signals-and-systems", "Signals & Systems"),
    ],
}

TOPICS = {
    "programming-fundamentals": ["Variables and types", "Control flow", "Functions and scope", "Arrays and strings", "Testing and debugging"],
    "object-oriented-programming": ["Classes and objects", "Encapsulation", "Inheritance", "Polymorphism", "Composition and interfaces"],
    "database-systems": ["Relational model", "SQL and joins", "Normalization", "Transactions", "Indexes and query plans"],
    "data-structures": ["Arrays and linked lists", "Stacks and queues", "Trees and heaps", "Hash tables", "Graph representations"],
    "information-security": ["Security goals", "Threat modeling", "Cryptography concepts", "Access control", "Secure development"],
    "artificial-intelligence": ["Problem formulation", "Search strategies", "Knowledge representation", "Uncertainty", "Responsible AI"],
    "computer-networks": ["Layered models", "IP addressing", "Routing", "Transport protocols", "Application services"],
    "software-engineering": ["Lifecycle models", "Requirements", "Architecture and design", "Testing", "Maintenance and teamwork"],
    "operating-systems": ["Processes and threads", "Scheduling", "Synchronization", "Memory management", "File systems"],
    "analysis-of-algorithms": ["Asymptotic analysis", "Recurrences", "Sorting and searching", "Greedy and dynamic programming", "Graph algorithms"],
    "theory-of-automata-and-formal-languages": ["Regular languages", "Finite automata", "Context-free grammars", "Pushdown automata", "Decidability"],
    "computer-architecture": ["Instruction sets", "Datapaths and control", "Pipelining", "Memory hierarchy", "I/O and performance"],
    "parallel-and-distributed-computing": ["Parallel models", "Concurrency", "Synchronization", "Distributed communication", "Consistency and scalability"],
    "software-construction-and-development": ["Modular design", "Code quality", "Version control", "Build and integration", "Refactoring"],
    "software-quality-engineering": ["Quality attributes", "Verification and validation", "Test design", "Reliability", "Quality measurement"],
    "software-requirement-engineering": ["Stakeholders", "Elicitation", "Specification", "Validation", "Change management"],
    "machine-learning": ["Learning paradigms", "Feature preparation", "Model evaluation", "Overfitting and regularization", "Responsible deployment"],
    "artificial-neural-networks-and-deep-learning": ["Neurons and layers", "Activation and loss", "Backpropagation", "Optimization", "Generalization"],
    "natural-language-processing": ["Text preprocessing", "Tokenization", "Language models", "Sequence tasks", "Evaluation and bias"],
    "data-mining": ["Data preparation", "Classification", "Clustering", "Association rules", "Evaluation"],
    "data-visualization": ["Chart selection", "Visual encoding", "Interaction", "Uncertainty", "Accessible design"],
    "big-data-analytics": ["Volume and velocity", "Distributed storage", "Batch and stream processing", "Partitioning", "Data governance"],
    "network-security": ["Network threats", "Segmentation", "Firewalls and filtering", "Detection and response", "Secure protocols"],
    "secure-software-design-and-development": ["Security requirements", "Trust boundaries", "Input handling", "Authentication and authorization", "Security testing"],
    "digital-forensics": ["Evidence handling", "Acquisition", "Integrity and hashing", "Timeline analysis", "Reporting"],
    "evolutionary-biology": ["Variation", "Natural selection", "Genetic drift", "Adaptation", "Population evidence"],
    "introduction-to-bioinformatics-and-computational-biology": ["Sequence representation", "Alignment", "Databases", "Phylogenetic analysis", "Reproducibility"],
    "fundamentals-of-genetics": ["DNA and genes", "Inheritance", "Alleles and genotypes", "Gene expression", "Population genetics"],
    "system-analysis": ["Problem definition", "Stakeholder needs", "Process modeling", "Data modeling", "Feasibility and validation"],
    "enterprise-resource-planning-systems": ["Integrated processes", "Master data", "Modules and workflows", "Implementation", "Governance and change"],
    "management-of-information-systems": ["Information systems in organizations", "Decision support", "Strategy alignment", "Risk and governance", "Business value"],
    "mobile-multimedia": ["Media representation", "Compression", "Streaming", "Mobile constraints", "User experience"],
    "game-design-and-development": ["Game loops", "Mechanics and feedback", "Prototyping", "Game architecture", "Playtesting"],
    "video-production-techniques": ["Pre-production", "Composition and capture", "Audio", "Editing", "Delivery formats"],
    "web-technologies": ["HTTP and URLs", "HTML semantics", "CSS layout", "JavaScript and the DOM", "Accessibility and security"],
    "database-administration-and-management": ["Backup and recovery", "Access management", "Monitoring", "Capacity and tuning", "Availability"],
    "system-and-network-administration": ["Configuration management", "Identity and access", "Monitoring", "Network services", "Incident response"],
    "digital-logic-design": ["Boolean algebra", "Combinational logic", "Sequential logic", "State machines", "Timing and interfaces"],
    "signals-and-systems": ["Continuous and discrete signals", "LTI systems", "Convolution", "Frequency response", "Sampling"],
}
TOPIC_FOCUSES = {
    "programming-fundamentals": [
        "choosing a representation that constrains the values a variable can hold",
        "controlling which statements run next, including repetition and branching",
        "reusing a named operation while managing where its names are visible",
        "processing ordered collections of values and character sequences",
        "finding and correcting defects with deliberate checks",
    ],
    "object-oriented-programming": [
        "creating instances from definitions that combine state and behavior",
        "hiding internal state behind a controlled public interface",
        "deriving a specialized type from a more general type",
        "allowing one interface to support different implementations",
        "assembling behavior from collaborating objects rather than a deep type hierarchy",
    ],
    "database-systems": [
        "organizing related records into relations with defined attributes",
        "selecting, combining and changing relational data with declarative queries",
        "reducing update anomalies by structuring dependencies across relations",
        "keeping a group of database changes atomic and consistent under concurrent work",
        "speeding up selected lookups while considering storage and write costs",
    ],
    "data-structures": [
        "storing indexed items contiguously for direct access",
        "linking elements so insertion does not require shifting a contiguous block",
        "representing hierarchical relationships and supporting priority removal",
        "mapping keys to locations for expected fast lookup",
        "modeling vertices and the connections between them",
    ],
    "information-security": [
        "preserving confidentiality, integrity and availability of information",
        "identifying assets, threats, weaknesses and mitigations before implementation",
        "using mathematical methods to protect information and verify authenticity",
        "limiting actions according to a verified identity and its permissions",
        "building safeguards into design, implementation and maintenance",
    ],
    "artificial-intelligence": [
        "defining states, actions, goals and costs for an intelligent agent",
        "exploring possible states to find a route toward a goal",
        "representing facts and relationships so a system can reason over them",
        "making decisions when observations or outcomes are uncertain",
        "considering transparency, fairness and human impact in AI systems",
    ],
    "computer-networks": [
        "separating communication responsibilities into interoperable layers",
        "identifying hosts and dividing an address space into networks",
        "choosing paths that move packets between different networks",
        "providing end-to-end delivery, ordering and flow behavior between applications",
        "supporting common application-level communication such as name lookup or web access",
    ],
    "software-engineering": [
        "organizing development work into defined activities and feedback stages",
        "discovering and documenting what users and systems need",
        "deciding how components interact and satisfy quality constraints",
        "checking behavior against expected results at multiple levels",
        "changing, supporting and improving a system after delivery",
    ],
    "operating-systems": [
        "tracking executing programs and the threads that share their resources",
        "deciding which ready task receives processor time next",
        "coordinating shared state so concurrent tasks do not corrupt it",
        "allocating address spaces and moving data between memory levels",
        "organizing persistent files and directories on storage",
    ],
    "analysis-of-algorithms": [
        "describing how resource use grows as input size increases",
        "solving running-time relations formed by recursive algorithms",
        "ordering items or locating a target in a collection",
        "building solutions through local choices or reused subproblem results",
        "solving problems whose inputs are vertices, edges and paths",
    ],
    "theory-of-automata-and-formal-languages": [
        "describing sets of strings that can be recognized by finite-state models",
        "modeling recognition with a finite number of states and transitions",
        "specifying nested strings with recursive production rules",
        "recognizing nested structures with a stack-like memory model",
        "determining whether a general class of problems has an algorithmic solution",
    ],
    "computer-architecture": [
        "defining the operations and programmer-visible state of a processor",
        "moving data through execution units under coordinated control signals",
        "overlapping instruction stages to improve throughput",
        "using multiple storage levels to balance capacity, cost and access time",
        "moving data between a processor and external devices while measuring bottlenecks",
    ],
    "parallel-and-distributed-computing": [
        "expressing work that can execute simultaneously across processing resources",
        "managing tasks that overlap in time and may access shared state",
        "ordering access to shared resources to prevent races and deadlocks",
        "exchanging messages between processes on separate machines",
        "balancing correctness guarantees with availability and growth across nodes",
    ],
    "software-construction-and-development": [
        "breaking an implementation into modules with clear responsibilities",
        "making code understandable, maintainable and consistent with conventions",
        "tracking changes so collaborators can review and restore earlier versions",
        "automating repeatable builds and combining changes safely",
        "improving internal structure without changing externally visible behavior",
    ],
    "software-quality-engineering": [
        "describing measurable properties such as reliability, usability and performance",
        "checking that a product is built correctly and meets user needs",
        "choosing test cases that reveal faults across input and behavior classes",
        "estimating whether software continues to perform correctly over time",
        "using evidence and measures to monitor product quality",
    ],
    "software-requirement-engineering": [
        "identifying people or systems affected by a proposed solution",
        "collecting needs through interviews, observation and other elicitation methods",
        "writing requirements that are clear, testable and traceable",
        "checking requirements with stakeholders for feasibility and shared meaning",
        "evaluating and tracing requirement changes over a project's lifecycle",
    ],
    "machine-learning": [
        "distinguishing supervised, unsupervised and other ways a model learns",
        "transforming raw inputs into useful, consistent model features",
        "measuring predictive performance on data not used to fit a model",
        "reducing a model's tendency to memorize training examples",
        "monitoring a model's behavior and limitations after deployment",
    ],
    "artificial-neural-networks-and-deep-learning": [
        "connecting weighted computational units into layers",
        "choosing nonlinear transformations and a training objective",
        "computing gradients backward through a network to update parameters",
        "adjusting parameters to reduce a defined loss function",
        "checking that performance generalizes beyond the training examples",
    ],
    "natural-language-processing": [
        "cleaning and normalizing text before computational analysis",
        "splitting text into units a model can process",
        "estimating patterns or probabilities over sequences of language",
        "solving tasks such as classification, tagging or sequence generation",
        "measuring model quality while checking for language and data bias",
    ],
    "data-mining": [
        "cleaning and transforming records before extracting patterns",
        "assigning examples to known categories from labeled data",
        "grouping examples by similarity without supplied category labels",
        "finding items that frequently occur together in transactions",
        "checking whether discovered patterns are useful and reliable",
    ],
    "data-visualization": [
        "matching a chart form to the comparison or trend being communicated",
        "mapping data values to position, color, size or other visual channels",
        "letting readers explore a display through filters or linked views",
        "showing uncertainty rather than implying unsupported precision",
        "making charts perceivable and understandable to diverse audiences",
    ],
    "big-data-analytics": [
        "handling datasets characterized by scale, speed or diverse formats",
        "storing data across multiple machines with distributed access",
        "processing bounded datasets in batches or continuously arriving events",
        "splitting data and work to improve distributed processing",
        "managing data quality, access, lineage and responsible use",
    ],
    "network-security": [
        "recognizing attacks against hosts, protocols and network services",
        "separating systems into zones to restrict unnecessary communication",
        "allowing or rejecting traffic according to explicit network rules",
        "detecting suspicious activity and coordinating a response",
        "protecting communications with protocols that provide security properties",
    ],
    "secure-software-design-and-development": [
        "turning security expectations into verifiable product requirements",
        "identifying where data or control crosses a trust boundary",
        "checking and constraining untrusted data before it affects a system",
        "proving identity and separately checking permitted actions",
        "testing for weaknesses throughout the development lifecycle",
    ],
    "digital-forensics": [
        "maintaining documented custody and handling of potential evidence",
        "creating a reliable copy of digital media for examination",
        "checking that evidence has not changed using a digest value",
        "ordering events from artifacts and timestamps to reconstruct activity",
        "communicating methods, findings and limitations in a defensible record",
    ],
    "evolutionary-biology": [
        "describing inherited differences among individuals in a population",
        "explaining how differential reproductive success changes trait frequencies",
        "modeling random changes in allele frequency, especially in small populations",
        "connecting inherited traits with improved reproductive success in an environment",
        "using population-level observations to evaluate evolutionary explanations",
    ],
    "introduction-to-bioinformatics-and-computational-biology": [
        "representing biological molecules as sequences that can be analyzed computationally",
        "comparing sequences to identify similarities and possible relationships",
        "retrieving structured biological records from curated repositories",
        "inferring evolutionary relationships from molecular or trait data",
        "recording data, methods and software so an analysis can be repeated",
    ],
    "fundamentals-of-genetics": [
        "relating hereditary information to genes and their molecular material",
        "predicting how inherited variants may pass between generations",
        "distinguishing an organism's allele combination from its observable traits",
        "explaining how genetic information is used to produce functional products",
        "studying genetic variation and change across populations",
    ],
    "system-analysis": [
        "framing a business or organizational problem before selecting a solution",
        "eliciting needs from people who use, operate or govern a system",
        "representing activities, decisions and flows in a process model",
        "describing entities and relationships that a system must manage",
        "comparing solution options against practical constraints and evidence",
    ],
    "enterprise-resource-planning-systems": [
        "connecting business functions through shared processes and information",
        "maintaining consistent reference records used by multiple departments",
        "coordinating work across modules using defined business rules",
        "planning configuration, migration, testing and rollout of an integrated suite",
        "managing access, accountability and organizational change around the system",
    ],
    "management-of-information-systems": [
        "understanding how technology-supported information flows serve an organization",
        "providing information that supports operational and managerial choices",
        "aligning technology investments with organizational objectives",
        "overseeing controls, accountability and risks in information systems",
        "evaluating how information systems contribute to organizational outcomes",
    ],
    "mobile-multimedia": [
        "representing images, audio and video in digital forms",
        "reducing media size while managing quality and fidelity trade-offs",
        "delivering media continuously while adapting to network conditions",
        "designing for limited battery, screen, compute and connectivity resources",
        "making media controls and presentation usable on handheld devices",
    ],
    "game-design-and-development": [
        "structuring repeated player actions, goals and rewards",
        "designing rules, choices and feedback that shape player experience",
        "testing a small playable version to explore a design assumption",
        "organizing game components, state and event behavior in software",
        "observing players to identify usability and balance problems",
    ],
    "video-production-techniques": [
        "planning a production through audience, script, schedule and shot preparation",
        "capturing images with deliberate framing, movement and exposure",
        "recording and balancing sound so dialogue and ambience remain clear",
        "assembling and refining footage into a coherent sequence",
        "exporting media with settings suited to its delivery platform",
    ],
    "web-technologies": [
        "understanding how browsers and servers exchange requests and responses",
        "structuring page content with meaningful elements",
        "controlling layout, presentation and responsive behavior",
        "responding to user events and updating page behavior",
        "building pages that work for assistive technology and resist common attacks",
    ],
    "database-administration-and-management": [
        "restoring service and data after loss or corruption",
        "granting database privileges according to operational need",
        "observing health, workload and error signals over time",
        "tuning resource use as workload and stored data grow",
        "reducing downtime through resilience and recovery planning",
    ],
    "system-and-network-administration": [
        "keeping system settings consistent through repeatable procedures",
        "managing accounts, credentials and permissions across services",
        "using logs and metrics to understand service health",
        "configuring shared protocols and network-facing services",
        "containing, investigating and recovering from operational incidents",
    ],
    "digital-logic-design": [
        "simplifying logic expressions using algebraic identities",
        "combining logic gates to produce outputs from current inputs",
        "storing state so outputs can depend on previous clocked inputs",
        "representing state transitions and outputs for sequential behavior",
        "checking signal timing and compatibility between connected components",
    ],
    "signals-and-systems": [
        "distinguishing signals that vary continuously from sampled sequences",
        "characterizing systems whose response to combined inputs follows linearity and time invariance",
        "computing the output of an LTI system from its input and impulse response",
        "examining how a system responds to different frequency components",
        "choosing sample rates and filters to represent a band-limited signal",
    ],
}

COURSES = []
seen = set()
for slug, title, group in CORE:
    COURSES.append({"slug": slug, "title": title, "group": group, "programs": [], "topics": TOPICS[slug]})
for program, entries in PROGRAMS.items():
    for slug, title in entries:
        if slug not in seen and slug not in {x[0] for x in CORE}:
            COURSES.append({"slug": slug, "title": title, "group": "Domain", "programs": [], "topics": TOPICS[slug]})
            seen.add(slug)
        next(c for c in COURSES if c["slug"] == slug)["programs"].append(program)

assert len(COURSES) == 39, len(COURSES)
assert all(len(TOPIC_FOCUSES[course["slug"]]) == len(course["topics"]) == 5 for course in COURSES)

def write(path: str, text: str) -> None:
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")

def slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")

def qset(course: dict) -> list[dict]:
    topics = course["topics"]
    course_index = next(i for i, item in enumerate(COURSES) if item["slug"] == course["slug"])
    # Each question applies a distinct study skill to a course-specific concept.
    stems = [
        "A team is considering {focus}. Which course topic is the closest match?",
        "Which topic best fits a study task about {focus}?",
        "When reviewing {focus} in a system design, which course area is most relevant?",
        "Which course concept directly addresses work involving {focus}?",
        "An assessment covers {focus}. Which topic label best matches the concept?",
    ]
    questions = []
    for i, correct in enumerate(topics):
        focus = TOPIC_FOCUSES[course["slug"]][i]
        prompt = stems[i].format(focus=focus)
        wrong = [topics[(i + 1) % 5], topics[(i + 2) % 5], topics[(i + 3) % 5]]
        opts = [correct] + wrong
        # Stable per-course rotation avoids every answer appearing at index zero.
        shift = (i + len(course["slug"])) % 4
        opts = opts[shift:] + opts[:shift]
        answer = opts.index(correct)
        questions.append({
            "id": f"{course['slug']}-sample-{i + 1}",
            "course": course["title"],
            "topic": correct,
            "question": prompt,
            "code": None,
            "language": None,
            "options": opts,
            "answer": answer,
            "explanation": f"The best match is “{correct}”: it covers {focus}. " + "; ".join(
                f"“{topic}” instead concerns {TOPIC_FOCUSES[course['slug']][topics.index(topic)]}"
                for topic in opts if topic != correct
            ) + ".",
            "cognitiveLevel": COGNITIVE_PATTERN[(course_index * 5 + i) % 100],
            "GA": GA_PATTERN[(course_index * 5 + i) % 100],
            "competency": competency_for(course, i),
            "difficulty": ["Easy", "Medium", "Medium", "Hard", "Easy"][i],
        })
    return questions

def weighted_pattern(weights: dict[str, int]) -> list[str]:
    total = sum(weights.values())
    counts = {key: 0 for key in weights}
    pattern = []
    for position in range(total):
        chosen = max(weights, key=lambda key: ((position + 1) * weights[key] - total * counts[key], -list(weights).index(key)))
        counts[chosen] += 1
        pattern.append(chosen)
    return pattern

COGNITIVE_PATTERN = weighted_pattern({"Understand": 25, "Apply": 30, "Analyze": 25, "Evaluate": 20})
GA_PATTERN = weighted_pattern({"GA2": 40, "GA3": 25, "GA4": 17, "GA5": 18})

def competency_for(course: dict, index: int) -> str:
    slug = course["slug"]
    if any(word in slug for word in ("network", "system-and-network", "digital-forensics")):
        values = ["networking/operations", "secure engineering", "performance/capacity estimation", "software/system design", "process/testing/tooling"]
    elif any(word in slug for word in ("security", "secure-software")):
        values = ["secure engineering", "software/system design", "networking/operations", "code reading/debugging", "process/testing/tooling"]
    elif any(word in slug for word in ("artificial-intelligence", "machine-learning", "neural", "natural-language")):
        values = ["AI/ML practice", "algorithms", "performance/capacity estimation", "data management/SQL", "process/testing/tooling"]
    elif any(word in slug for word in ("database", "data-mining", "data-visualization", "big-data", "bioinformatics", "genetics")):
        values = ["data management/SQL", "performance/capacity estimation", "software/system design", "algorithms", "process/testing/tooling"]
    elif any(word in slug for word in ("operating-system", "parallel", "distributed", "signals-and-systems")):
        values = ["concurrency/synchronisation", "performance/capacity estimation", "software/system design", "networking/operations", "process/testing/tooling"]
    elif any(word in slug for word in ("algorithm", "data-structure", "automata", "digital-logic", "computer-architecture")):
        values = ["algorithms", "performance/capacity estimation", "code reading/debugging", "software/system design", "process/testing/tooling"]
    elif any(word in slug for word in ("software", "requirement", "enterprise", "management-of-information", "game", "video", "mobile", "web")):
        values = ["software/system design", "process/testing/tooling", "code reading/debugging", "secure engineering", "performance/capacity estimation"]
    else:
        values = ["code reading/debugging", "software/system design", "process/testing/tooling", "algorithms", "performance/capacity estimation"]
    return values[index]

NAV = [
    ("index.html", "Home"), ("criteria.html", "Exam criteria"),
    ("syllabus.html", "Syllabus"), ("practice.html", "Practice"),
    ("mock.html", "Full mock"), ("part-b.html", "Part B"),
    ("study-plans.html", "Study plans"), ("progress.html", "Progress"),
    ("blog.html", "Articles"), ("about.html", "About"),
]
FOOTER = ("NSCT Prep is an independent preparation website. It is not affiliated with, endorsed by, or connected to "
          "HEC, NCEAC, PSEB, ETC or any government body. All questions are original and for practice only.")
DESCRIPTION = "Free, no-login NSCT 2027 practice for Pakistani computing and IT students. Explore course topics, original questions, mock exams and study plans."

def page(title: str, desc: str, slug: str, content: str, *, page_type="WebPage", extra_head="") -> str:
    title = title[:59]
    desc = desc[:154]
    links = "".join(f'<a href="./{href}">{label}</a>' for href, label in NAV)
    site_url = SITE_URL.rstrip("/")
    canonical = f"{site_url}/{slug}"
    breadcrumb = [{"@type": "ListItem", "position": 1, "name": "Home", "item": f"{site_url}/index.html"},
                 {"@type": "ListItem", "position": 2, "name": title, "item": canonical}]
    schema = {"@context": "https://schema.org", "@type": page_type, "name": title,
              "description": desc, "url": canonical,
              "publisher": {"@type": "Organization", "name": "SkillSprint NSCT"},
              "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": breadcrumb}}
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{canonical}"><meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title, quote=True)}"><meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{canonical}"><meta name="twitter:card" content="summary">
<meta name="theme-color" content="#f5f7fb"><link rel="icon" href="./favicon.svg" type="image/svg+xml"><link rel="manifest" href="./manifest.webmanifest">
<link rel="stylesheet" href="./assets/css/site.css">{extra_head}
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
<script src="./assets/js/ads-config.js" defer></script>
</head>
<body data-page="{html.escape(slug)}">
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="header-inner"><a class="brand" href="./index.html" aria-label="SkillSprint NSCT home"><span class="brand-mark">S</span><span>SkillSprint <small>NSCT</small></span></a>
<button class="menu-toggle" aria-expanded="false" aria-controls="primary-nav">Menu</button><nav id="primary-nav" aria-label="Main navigation">{links}</nav>
<button class="theme-toggle" type="button" aria-label="Toggle color theme">◐</button></div></header>
<div class="ad-slot" data-ad-position="top" aria-label="Optional advertisement"><span>Optional ad placement · disabled until configured and allowed</span></div>
<main id="main" class="container">{content}</main>
<footer class="site-footer"><div class="container footer-grid"><div><a class="brand footer-brand" href="./index.html"><span class="brand-mark">S</span><span>SkillSprint <small>NSCT</small></span></a><p>Free, independent exam preparation. Study at your pace; your progress stays on this device.</p></div>
<div><strong>Explore</strong><a href="./syllabus.html">Course syllabus</a><a href="./practice.html">Practice questions</a><a href="./checklist-CS.html">Printable checklist</a></div>
<div><strong>Information</strong><a href="./privacy.html">Privacy</a><a href="./terms.html">Terms</a><a href="./disclaimer.html">Disclaimer</a><a href="./contact.html">Contact</a><a href="./ads-readiness.html">Ads readiness checklist</a><button type="button" class="text-button ad-preferences-button" id="open-ad-choices">Ad privacy choices</button><a href="./index.html#support">Support us by sharing</a></div></div>
<div class="container footer-note"><p>{html.escape(FOOTER)}</p><p>Official details may change. Always confirm on the HEC website.</p><small>© 2026 SkillSprint NSCT · Independent preparation resource</small></div></footer>
<div id="consent-banner" class="consent-banner" role="region" aria-label="Optional advertising choices" hidden><div><strong>Optional ads and privacy</strong><p>Ads are optional and are not needed to use SkillSprint. Choose whether to allow advertising technology on this device. Your choice is saved locally. Ad scripts remain off until the site owner configures an approved publisher account and required consent tools.</p></div><div class="consent-actions"><button id="consent-essential" class="button secondary small">Essential only</button><button id="consent-ads" class="button small">Allow ads</button></div></div>
<script src="./assets/js/app.js" defer></script></body></html>'''

def cards(courses: list[dict]) -> str:
    return "".join(f'<a class="course-card" href="./course-{c["slug"]}.html"><span class="eyebrow">{c["group"]}</span><strong>{html.escape(c["title"])}</strong><span>View topics and practice →</span></a>' for c in courses)

def course_page(course: dict) -> None:
    title = course["title"]
    slug = f'course-{course["slug"]}.html'
    topics = "".join(f'<li><label class="check-row"><input type="checkbox" data-topic-check="{html.escape(course["slug"] + ":" + t)}"> <span>{html.escape(t)}</span></label></li>' for t in course["topics"])
    outcomes = "".join(f"<li>Explain and apply foundational ideas in {html.escape(t.lower())}.</li>" for t in course["topics"][:3])
    related = [c for c in COURSES if c["slug"] != course["slug"] and (c["group"] == course["group"] or set(c["programs"]) & set(course["programs"]))][:4]
    content = f'''<nav class="breadcrumbs"><a href="./index.html">Home</a> / <a href="./syllabus.html">Syllabus</a> / {html.escape(title)}</nav>
<section class="page-hero compact"><span class="eyebrow">{course["group"]} course · {", ".join(course["programs"]) if course["programs"] else "All programmes"}</span><h1>{html.escape(title)}</h1>
<p>Phase 2 study map: a practical topic checklist and five original sample questions. This is not a complete question bank or an official syllabus.</p><div class="hero-actions"><a class="button" href="./practice.html?course={course["slug"]}">Practice this course</a><button class="button secondary" onclick="window.print()">Print checklist</button></div></section>
<section class="content-card"><h2>Course details</h2><p><strong>Credits:</strong> to be confirmed on the HEC website. <strong>Prerequisites:</strong> to be confirmed on the HEC website.</p><p><strong>Topic outline:</strong> suggested foundational study areas based on the course title; verify the official outline with HEC before relying on it.</p><h3>Topic checklist</h3><ul class="topic-list">{topics}</ul><h3>Derived learning outcomes</h3><ul>{outcomes}</ul></section>
<section class="content-card"><h2>Original Phase 2 sample set</h2><p>Five sample questions are provided for this course. They are a small preview, not a 100-question bank.</p><a class="button" href="./practice.html?course={course["slug"]}">Start practice</a></section>
<section><h2>Related courses</h2><div class="course-grid">{cards(related)}</div></section>
<details class="faq"><summary>Are these official HEC syllabus topics?</summary><p>No. Treat this as a suggested revision checklist; official programme details and course outlines may change. Confirm them on the HEC website.</p></details>'''
    write(slug, page(f"{title} Syllabus & Practice | SkillSprint", f"Review suggested {title} topics, track your checklist and try five original NSCT practice questions.", slug, content, page_type="Course"))

def generate() -> None:
    (ROOT / "assets" / "data" / "questions").mkdir(parents=True, exist_ok=True)
    write("assets/data/courses.json", json.dumps({"programs": {p: [s for s, _ in vals] for p, vals in PROGRAMS.items()},
          "courses": COURSES}, ensure_ascii=False, indent=2))
    for course in COURSES:
        write(f'assets/data/questions/{course["slug"]}.json', json.dumps(qset(course), ensure_ascii=False, indent=2))
        course_page(course)

    program_options = "".join(f'<option value="{p}">{p}</option>' for p in PROGRAMS)
    home = f'''<section class="hero"><div class="hero-copy"><span class="eyebrow">Free · no login · made for learners</span><h1>Prepare with purpose.<br><span class="accent">Sprint toward your next step.</span></h1>
<p>Original practice for Pakistani computing and IT students preparing for NSCT 2027. Learn one concept at a time, build a plan, and keep your progress on your device.</p><div class="hero-actions"><a class="button" href="./practice.html">Start practicing</a><a class="button secondary" href="./criteria.html">Understand the exam</a></div><p class="notice">Independent resource, not an official HEC site. Exam details below were supplied for this project and must be confirmed on HEC.</p></div>
<aside class="countdown-card"><span class="eyebrow">User-provided exam date</span><strong id="countdown">Jan 23–24, 2027</strong><span>Nationwide CBT · dates subject to official confirmation</span><div class="countdown-number" id="days-left" aria-live="polite">—</div><small>days to Jan 23, 2027</small></aside></section>
<section class="section-block"><div class="section-heading"><div><span class="eyebrow">Choose your route</span><h2>Build a focused study path</h2></div></div><div class="controls"><label>Programme <select id="home-program"><option value="">Select programme</option>{program_options}</select></label><label>Find a course <input id="home-search" type="search" placeholder="Search course topics" autocomplete="off"></label></div><div id="home-course-grid" class="course-grid">{cards(COURSES[:6])}</div><p class="center"><a class="text-link" href="./syllabus.html">Browse all 39 unique course sets →</a></p></section>
<section class="section-block feature-grid"><article class="feature-card"><span>01</span><h2>Practice in short bursts</h2><p>Instant feedback, filters, bookmarks and explanations for original sample items.</p><a href="./practice.html">Explore practice →</a></article><article class="feature-card"><span>02</span><h2>Try a full mock</h2><p>A timed interface that transparently handles the limited Phase 2 sample pool.</p><a href="./mock.html">Open mock exam →</a></article><article class="feature-card"><span>03</span><h2>Write better prompts</h2><p>Six original Part B scenarios, a 30-minute timer and a self-assessment rubric.</p><a href="./part-b.html">Practice Part B →</a></article></section>
<section class="callout" id="support"><div><span class="eyebrow">Your data stays yours</span><h2>No account. No tracking by default.</h2><p>Topics, bookmarks, scores and streaks stay in this browser. Export or import a JSON backup any time.</p><p>Support this free resource by sharing it with a classmate.</p></div><button id="share-site" class="button secondary" type="button">Share SkillSprint</button><a class="button secondary" href="./progress.html">View progress tools</a></section>
<section class="section-block"><h2>Clear, cautious exam guidance</h2><p>We preserve supplied NSCT details as unverified, user-provided information and avoid presenting this independent project as affiliated with any institution.</p><a href="./disclaimer.html">Read the full disclaimer →</a></section>'''
    write("index.html", page("SkillSprint NSCT | Free NSCT 2027 Preparation", DESCRIPTION, "index.html", home))

    criteria = '''<nav class="breadcrumbs"><a href="./index.html">Home</a> / Exam criteria</nav><section class="page-hero compact"><span class="eyebrow">User-provided information · verify before relying</span><h1>Exam criteria and format</h1><p>The details on this page were supplied as project requirements. They are not independently verified official announcements.</p><a class="button" href="https://www.hec.gov.pk/" rel="noopener">Confirm on the HEC website</a></section>
<div class="notice warning"><strong>Important:</strong> Official details may change. Always confirm on the HEC website. No affiliation or endorsement is claimed.</div>
<div class="stat-grid"><article><strong>Jan 23–24, 2027</strong><span>User-provided dates</span></article><article><strong>2h 30m</strong><span>Supplied total duration</span></article><article><strong>Part A + Part B</strong><span>Supplied format</span></article></div>
<section class="content-card"><h2>Supplied eligibility and registration notes</h2><p>Mandatory for 7th/8th semester computing/IT degree students across main, sub, constituent and affiliated campuses; registration through a university focal person. These statements are unverified and must be checked with HEC.</p></section>
<section class="content-card"><h2>Part A — supplied format</h2><ul><li>Two hours; approximately 50–70 MCQs.</li><li>Single best answer from four options; equal marks; no negative marking; no calculator.</li><li>75% computing core: 10 courses, 10% each. 25% domain: three programme courses, 8.33% each.</li><li>Code languages: C, C++, Java, Python and standard SQL; maximum 15 lines.</li><li>Assumptions supplied: 64-bit platform; int 4 bytes, double 8 bytes, pointer 8 bytes; MB/Mbps decimal.</li></ul></section>
<section class="content-card"><h2>Supplied assessment distributions</h2><p><strong>Cognitive level:</strong> Understand 25%, Apply 30%, Analyze 25%, Evaluate 20%.</p><p><strong>Graduate attributes:</strong> GA2 40%, GA3 25%, GA4 17%, GA5 18%.</p><p><strong>Competency areas:</strong> code reading/debugging, performance/capacity estimation, software/system design, data management/SQL, secure engineering, AI/ML practice, networking/operations, process/testing/tooling, concurrency/synchronisation and algorithms.</p></section>
<section class="content-card"><h2>Part B — supplied rubric</h2><p>30 minutes; prompt-writing in plain text, no internet or AI; around 300–600 words as a soft limit. Only the prompt is graded. 100 marks: C1 20, C2 25, C3 25, C4 20, C5 10. Each criterion uses level 0–4 with weighted scoring.</p><p>Supplied bands: Distinguished 80–100; Proficient 65–79; Competent 50–64; Not yet competent 0–49.</p><a href="./part-b.html">Read rubric and practice scenarios →</a></section>'''
    write("criteria.html", page("NSCT Exam Criteria and Format | SkillSprint", "Review user-provided NSCT exam structure, eligibility notes, Part A and Part B assessment details. Confirm all facts with HEC.", "criteria.html", criteria))

    syllabus = f'''<nav class="breadcrumbs"><a href="./index.html">Home</a> / Syllabus</nav><section class="page-hero compact"><span class="eyebrow">39 unique Phase 2 sample sets</span><h1>Syllabus and course index</h1><p>Suggested foundational study maps with local checklists. Exact official course topics, credits and prerequisites are to be confirmed on the HEC website.</p></section>
<div class="notice">Course names and programme mapping here were supplied for this project. The topic lists are practical revision suggestions, not official syllabus extracts.</div>
<div class="controls"><label>Search courses <input id="syllabus-search" type="search" placeholder="Search by course or programme"></label><label>Programme <select id="syllabus-program"><option value="">All courses</option>{program_options}</select></label></div>
<h2>Core courses</h2><div class="course-grid">{cards(COURSES[:10])}</div>{''.join(f'<section class="section-block"><h2>{p} programme domain</h2><div class="course-grid">{cards([c for c in COURSES if p in c["programs"]])}</div><a class="text-link" href="./checklist-{p}.html">Print {p} one-page checklist →</a></section>' for p in PROGRAMS)}'''
    write("syllabus.html", page("NSCT Syllabus and Course Index | SkillSprint", "Browse all 10 core and 29 unique domain course sets, suggested study topics and printable programme checklists.", "syllabus.html", syllabus))

    practice = '''<nav class="breadcrumbs"><a href="./index.html">Home</a> / Practice</nav><section class="page-hero compact"><span class="eyebrow">Original Phase 2 samples</span><h1>Practice questions</h1><p>Choose instant practice or a timed 20-question session. Each course currently has five sample questions—not a complete bank.</p></section>
<div class="practice-toolbar"><label>Mode <select id="practice-mode"><option value="instant">Instant feedback</option><option value="timed">Timed · 20 questions · 40 minutes</option><option value="review">Review wrong / bookmarked</option></select></label><label>Course <select id="practice-course"><option value="">All courses</option></select></label><label>Cognitive level <select id="filter-cognitive"><option value="">All levels</option><option>Understand</option><option>Apply</option><option>Analyze</option><option>Evaluate</option></select></label><label>GA <select id="filter-ga"><option value="">All GAs</option><option>GA2</option><option>GA3</option><option>GA4</option><option>GA5</option></select></label><label>Difficulty <select id="filter-difficulty"><option value="">All</option><option>Easy</option><option>Medium</option><option>Hard</option></select></label></div>
<div class="practice-toolbar"><label>Competency <select id="filter-competency"><option value="">All competencies</option></select></label><button id="start-practice" class="button">Load questions</button><span id="practice-pool-note" aria-live="polite"></span><span id="practice-clock" aria-live="polite"></span></div>
<div class="progress-track"><span id="practice-progress"></span></div><section id="practice-area" aria-live="polite"><div class="empty-state">Choose filters, then load questions.</div></section>
<section id="practice-results" class="content-card" hidden></section><p><a href="./progress.html">See saved scores and progress →</a></p>'''
    write("practice.html", page("NSCT Practice Questions | SkillSprint", "Try original NSCT sample questions with feedback, filters, bookmarking and timed practice. No login required.", "practice.html", practice))

    mock = '''<nav class="breadcrumbs"><a href="./index.html">Home</a> / Full mock</nav><section class="page-hero compact"><span class="eyebrow">Timed assessment</span><h1>Full mock exam</h1><p>Simulates the supplied 60-question, two-hour Part A format. The Phase 2 pool has only five items per unique course; the mock uses the available pool without duplicating questions.</p></section>
<div class="notice warning">Pool limitation: this preview cannot always provide 45 core + 15 domain unique questions. It shows the actual available count, keeps section labels clear, and never repeats an item. Build your own exam is not an official simulation.</div>
<div class="controls"><label>Programme <select id="mock-program"><option value="">Select programme</option>''' + program_options + '''</select></label><button id="start-mock" class="button">Start mock</button><span id="mock-clock" aria-live="polite"></span></div>
<div id="mock-area"></div><section id="mock-results" class="content-card" hidden></section>'''
    write("mock.html", page("NSCT Full Mock Exam | SkillSprint", "Timed two-hour mock interface for NSCT practice with navigation, flagging and section-level results; limited pool explained.", "mock.html", mock))

    scenarios = [
        ("A campus clinic wants a safe appointment-booking assistant", "Design a prompt that asks an AI to help draft a requirements plan for a campus clinic appointment-booking assistant. Address privacy, roles, booking conflicts and validation."),
        ("A small retailer needs a stock dashboard", "Design a prompt to request a clear data-analysis plan for a small retailer's stock records. Specify questions, assumptions, data-quality checks and useful output formats."),
        ("A library is migrating its catalogue", "Design a prompt for an implementation plan to migrate a library catalogue to a new database. Include constraints, staged checks, rollback and acceptance criteria."),
        ("A student team is debugging an intermittent failure", "Design a prompt that asks for a systematic debugging investigation of an intermittent failure in a student-built web service. Require evidence-led hypotheses and safe tests."),
        ("A local service needs a network upgrade", "Design a prompt for a network upgrade proposal for a small local service. Include requirements gathering, security, availability, cost trade-offs and a validation plan."),
        ("A dataset may contain sensitive attributes", "Design a prompt for a responsible machine-learning project review of a dataset that may contain sensitive attributes. Require leakage checks, evaluation design, limitations and safeguards."),
    ]
    scenario_json = [{"title": t, "prompt": p} for t, p in scenarios]
    write("assets/data/part-b-scenarios.json", json.dumps(scenario_json, ensure_ascii=False, indent=2))
    partb = '''<nav class="breadcrumbs"><a href="./index.html">Home</a> / Part B</nav><section class="page-hero compact"><span class="eyebrow">Prompt-writing practice</span><h1>Part B practice studio</h1><p>Choose an original scenario, set a 30-minute timer, and draft a prompt in plain text. Your writing stays in this browser unless you export it.</p></section>
<div class="notice warning">For exam-style rehearsal, write without internet or AI assistance. This is a practice tool; official exam rules take precedence.</div><div class="partb-controls"><label>Scenario <select id="scenario-select"></select></label><button id="start-partb" class="button">Start 30-minute timer</button><span id="partb-clock" aria-live="polite">30:00</span></div><div id="scenario-prompt" class="content-card"></div>
<label class="editor-label" for="partb-editor">Your prompt draft</label><textarea id="partb-editor" rows="16" placeholder="Write the prompt only. Do not include an answer to the scenario."></textarea>
<div class="word-meter"><span id="word-count">0 words</span><span>Suggested range: 300–600 words (soft limit)</span><span id="word-status">Below suggested range</span></div>
<section class="content-card"><h2>Self-assessment rubric</h2><p>Supplied weights and bands are unverified. Rate each dimension 0–4, then review the guide below. This is self-study, not official grading.</p><div id="rubric-controls"></div><div id="rubric-total" aria-live="polite">Estimated self-check: 0 / 100 · Not yet competent</div><button id="save-partb" class="button secondary">Save draft on this device</button></section>
<section class="content-card"><h2>Strong prompt checklist</h2><ul><li>Set a role and a concrete task.</li><li>Provide relevant context, constraints and assumptions.</li><li>Ask for an organized output with explicit sections or format.</li><li>Specify verification, edge cases and quality criteria.</li><li>State safety, privacy or ethical limits where relevant.</li></ul><details><summary>See three reusable prompt patterns</summary><ul><li><strong>Plan:</strong> “Act as a requirements analyst. Given [context and users], produce [deliverable] with assumptions, out-of-scope items, risks and acceptance checks. Ask questions instead of inventing missing facts.”</li><li><strong>Debug:</strong> “Review [minimal evidence] for plausible causes. Separate observations from hypotheses, propose safe tests in priority order, and state what result would confirm or reject each cause.”</li><li><strong>Evaluate:</strong> “Assess [proposal] against [criteria and constraints]. Return a comparison table, identify evidence gaps and edge cases, and recommend the next validation step.”</li></ul><p>Adapt the pattern to the chosen scenario. These are practice templates, not official sample answers.</p></details></section>
<section class="content-card"><h2>Supplied C1–C5 rubric</h2><p>C1 task understanding (20), C2 context and constraints (25), C3 clarity and structure (25), C4 verification and quality controls (20), C5 responsible use (10). Each criterion is self-rated from level 0 to 4; weighted points are weight × level ÷ 4. Bands: Distinguished 80–100, Proficient 65–79, Competent 50–64, Not yet competent 0–49.</p></section>'''
    write("part-b.html", page("NSCT Part B Prompt Writing Practice | SkillSprint", "Practice six original Part B scenarios with a 30-minute timer, word counter, rubric self-assessment and local draft saving.", "part-b.html", partb))

    plans = '''<nav class="breadcrumbs"><a href="./index.html">Home</a> / Study plans</nav><section class="page-hero compact"><span class="eyebrow">Flexible revision schedules</span><h1>Study plans</h1><p>Use these as adaptable frameworks, not official exam guidance. Adjust around your semester and verified syllabus.</p></section>
<div class="plan-grid"><section class="content-card"><h2>8-week plan</h2><ol><li><strong>Week 1:</strong> Baseline diagnostic; Programming Fundamentals and OOP.</li><li><strong>Week 2:</strong> Database Systems and Data Structures.</li><li><strong>Week 3:</strong> Information Security and Computer Networks.</li><li><strong>Week 4:</strong> Artificial Intelligence and Operating Systems.</li><li><strong>Week 5:</strong> Software Engineering and Analysis of Algorithms.</li><li><strong>Week 6:</strong> Rotate through your three programme-domain courses.</li><li><strong>Week 7:</strong> Mixed timed sets; revisit weak topics and practise Part B.</li><li><strong>Week 8:</strong> Full mock, error review, light recall and rest.</li></ol></section>
<section class="content-card"><h2>4-week plan</h2><ol><li><strong>Week 1:</strong> Core courses 1–5; diagnostic and daily retrieval practice.</li><li><strong>Week 2:</strong> Core courses 6–10; keep an error log.</li><li><strong>Week 3:</strong> Three domain courses plus targeted core review.</li><li><strong>Week 4:</strong> Timed mixed practice, Part B scenarios, mock and final review.</li></ol><p>For either plan: choose realistic sessions, alternate topics, and include rest days.</p></section></div>
<h2>Choose your programme checklist</h2><div class="course-grid">''' + "".join(f'<a class="course-card" href="./checklist-{p}.html"><strong>{p} printable checklist</strong><span>Open and print →</span></a>' for p in PROGRAMS) + '''</div>'''
    write("study-plans.html", page("NSCT 4- and 8-Week Study Plans | SkillSprint", "Flexible four- and eight-week NSCT study plans for core and programme courses, with printable checklists.", "study-plans.html", plans))

    progress = '''<nav class="breadcrumbs"><a href="./index.html">Home</a> / Progress</nav><section class="page-hero compact"><span class="eyebrow">Local to this browser</span><h1>Your progress</h1><p>Checklists, practice history, bookmarks and streak are saved on this device only. No account is created.</p></section>
<div class="stat-grid"><article><strong id="stat-answered">0</strong><span>Questions answered</span></article><article><strong id="stat-correct">0%</strong><span>Accuracy</span></article><article><strong id="stat-streak">0 days</strong><span>Study streak</span></article></div><section class="content-card"><h2>Recent sessions</h2><div id="progress-history">No sessions yet. Try a practice set to begin.</div></section>
<section class="content-card"><h2>Backup your data</h2><p>Export your local progress as JSON. Import a previous SkillSprint export to restore it. Import replaces current local progress after validation.</p><button id="export-data" class="button">Export JSON</button><label class="button secondary file-button">Import JSON<input id="import-data" type="file" accept="application/json"></label><p id="backup-status" aria-live="polite"></p><button id="clear-data" class="text-button">Clear all local progress</button><div id="clear-confirm" class="notice warning" hidden><p>Clear all checklists, bookmarks, drafts and scores saved on this device? This cannot be undone.</p><button id="confirm-clear" class="button">Clear saved data</button> <button id="cancel-clear" class="button secondary">Cancel</button></div></section>'''
    write("progress.html", page("NSCT Study Progress Dashboard | SkillSprint", "View locally saved NSCT practice scores, topic progress, bookmarks and streak; export or import a JSON backup.", "progress.html", progress))

    articles = [
        ("active-recall-for-computing", "A practical active-recall routine for computing courses", "Replace rereading loops with short retrieval sessions: close the notes, explain one idea, solve a small example, then check what you missed. Mix a few related topics only after you can recall each one alone. Keep an error log with the misconception, correction and a question to retry later. Space revisits across days rather than repeating the same item immediately. With a small sample bank, write your own variations and verify them against course material; do not mistake repeated exposure for broad exam coverage."),
        ("how-to-review-mcq-errors", "How to turn MCQ mistakes into a useful error log", "After an incorrect answer, name the reason before reading the explanation: missing concept, misread condition, weak calculation, or rushed choice. Record the topic and the clue that should have changed your decision. Then create a new question in your own words and revisit it after a delay. Track accuracy by topic, but interpret small samples cautiously. A five-question sample set is a diagnostic prompt, not a reliable estimate of mastery or an official exam distribution."),
        ("spaced-practice-under-time", "Spaced practice when your study time is limited", "Choose a modest daily block you can sustain. Revisit material after increasing gaps, interleave a small number of topics, and reserve time for explanations rather than only scoring. When time is tight, prioritize known weak areas and high-value foundations, not a promise that a schedule predicts exam content. Protect breaks and sleep. A plan is useful only when it can adapt to classes, work and the official syllabus."),
        ("designing-clear-prompts", "A framework for writing clear, testable prompts", "A useful prompt makes the task observable: state the role, goal, audience, context, constraints and desired output. Ask for assumptions and missing information explicitly. Add checks that make quality assessable, such as edge cases, evidence, tests or a structured comparison. For sensitive tasks, define privacy and safety boundaries. Avoid asking a model to invent unknown facts. In an exam setting, follow the rules provided by the official exam authority; this practice resource does not replace them."),
        ("understanding-exam-details", "How to verify exam details before you prepare", "Separate a preparation resource from an official announcement. Confirm the exam name, dates, eligibility, registration route, format, permitted materials and syllabus directly through the relevant official HEC channels and your university focal person. Save the announcement date and check for updates. If two sources conflict, do not rely on an unofficial summary. Details on SkillSprint are user-provided and subject to confirmation; no affiliation is implied."),
    ]
    blog_cards = []
    for slug, title, body in articles:
        filename = f"article-{slug}.html"
        article_html = f'<nav class="breadcrumbs"><a href="./index.html">Home</a> / <a href="./blog.html">Articles</a> / {html.escape(title)}</nav><article class="article"><span class="eyebrow">Study skills · original article</span><h1>{html.escape(title)}</h1><p class="article-lede">{html.escape(body)}</p><h2>Try it this week</h2><p>Pick one course from the <a href="./syllabus.html">course index</a>, set a short target, and review what you learn against your verified course material. Track your practice in the <a href="./progress.html">local dashboard</a>.</p><p><strong>Reminder:</strong> Exam specifics must be confirmed on the HEC website.</p></article>'
        write(filename, page(f"{title} | SkillSprint", body, filename, article_html, page_type="Article"))
        blog_cards.append(f'<a class="article-card" href="./{filename}"><span class="eyebrow">Study skills</span><h2>{html.escape(title)}</h2><p>{html.escape(body[:150])}…</p><span>Read article →</span></a>')
    write("blog.html", page("NSCT Study Articles | SkillSprint", "Original practical articles on active recall, spaced practice, MCQ review, prompt writing and verifying exam details.", "blog.html", '<nav class="breadcrumbs"><a href="./index.html">Home</a> / Articles</nav><section class="page-hero compact"><span class="eyebrow">Original learning guides</span><h1>Study better, one habit at a time</h1><p>Practical guidance that complements—not replaces—your verified course material.</p></section><div class="article-grid">' + "".join(blog_cards) + "</div>"))

    static_pages = {
        "about.html": ("About SkillSprint NSCT", "About SkillSprint, an independent, free NSCT preparation project for computing and IT students.", "About this project", "<p>SkillSprint NSCT is an independent learning resource for Pakistani computing and IT students. It offers original sample practice, suggested topic checklists and study tools. It is not an official exam portal, does not register candidates and does not guarantee exam outcomes.</p><p>Phase 2 contains five sample items for each of 39 unique courses. Larger course banks are a future phase and are not represented as available here.</p>"),
        "contact.html": ("Contact SkillSprint NSCT", "Send feedback about corrections, accessibility, original practice content or issues with this static preparation website.", "Contact", '<p>This static website has no message server and does not transmit form entries. Use the form to prepare and download a feedback note, then send it through the project channel where you found this site. Do not include student records or sensitive personal information.</p><form id="feedback-form" class="content-card"><label class="editor-label" for="feedback-topic">Feedback topic</label><select id="feedback-topic"><option>Correction</option><option>Accessibility</option><option>Practice question issue</option><option>Website problem</option><option>Other feedback</option></select><label class="editor-label" for="feedback-message">Your note</label><textarea id="feedback-message" rows="8" required maxlength="5000" placeholder="Describe the issue without including private information."></textarea><button class="button" type="submit">Download feedback note</button><p id="feedback-status" aria-live="polite"></p></form>'),
        "privacy.html": ("Privacy Policy | SkillSprint NSCT", "Privacy information: local-only study data, no accounts, no analytics or third-party tracking enabled by default.", "Privacy", "<p>No account or backend is used. Study checklists, answers, bookmarks, scores, streaks and Part B drafts are stored in browser localStorage on this device. Clearing browser data removes them. Export/import is available in Progress.</p><p>Analytics configuration is empty and disabled. Ad placements are placeholders; ad scripts load only if the site owner configures an approved publisher account and the visitor allows ads. Your ad-choice preference is stored in this browser. You can reopen preferences with the “Ad privacy choices” link in the footer. If ads or analytics are activated, the site owner must publish accurate disclosures and comply with the applicable privacy rules. A Google-certified CMP integrated with TCF is required for personalized Google ads served to users in the EEA, UK or Switzerland; this basic site preference is not a certified CMP.</p><p>The service worker may cache static site files for offline use. It does not transmit study data.</p>"),
        "terms.html": ("Terms of Use | SkillSprint NSCT", "Terms for using SkillSprint NSCT independent exam-preparation materials and local study tools.", "Terms of use", "<p>Use this free resource for personal study. Practice questions and study maps are original learning aids and may contain errors; verify learning against trusted course material and official exam communications. No score, outcome or exam coverage is guaranteed.</p><p>Do not use the site to misrepresent affiliation or violate official examination rules. You are responsible for keeping exported backups safe.</p>"),
        "disclaimer.html": ("Disclaimer | SkillSprint NSCT", "SkillSprint is independent and unaffiliated. Supplied NSCT dates, eligibility, format and weighting require official confirmation.", "Disclaimer", f"<p>{html.escape(FOOTER)}</p><p>Exam dates, eligibility, registration, format, assessment distributions, assumptions and rubric details shown here were supplied for this project and have not been independently verified. Official details may change. Always confirm on the HEC website and with your university focal person.</p><p>Course names and programme mapping are user-provided. Suggested topic outlines are not official syllabus extracts; uncertain credit and prerequisite details are explicitly marked to be confirmed on the HEC website.</p>"),
        "ads-readiness.html": ("Ads Readiness Checklist | SkillSprint NSCT", "Practical pre-application checklist for original content, privacy, navigation, consent, ad setup and search visibility. Approval or traffic is not guaranteed.", "Ads readiness checklist", '<p>This checklist is informational, not an endorsement or a guarantee of acceptance, traffic or earnings. Advertising programme requirements change; review the current official publisher policies and application instructions before applying.</p><ol class="ads-checklist"><li><label class="check-row"><input type="checkbox" data-topic-check="ads:domain"> Confirm you control the final public domain/site and all pages use its canonical URL.</label></li><li><label class="check-row"><input type="checkbox" data-topic-check="ads:original"> Review every page for accurate, original, useful content; expand or remove anything thin, duplicated, incomplete or misleading. Keep building expert-reviewed course guides and meaningful practice rather than publishing thin pages to inflate page count.</label></li><li><label class="check-row"><input type="checkbox" data-topic-check="ads:navigation"> Test navigation, mobile layout, accessibility, page speed, HTTPS and all internal links on the deployed site.</label></li><li><label class="check-row"><input type="checkbox" data-topic-check="ads:policies"> Publish and review current Privacy, Terms, Disclaimer and Contact information; keep them truthful about local storage, ads, analytics and data sharing.</label></li><li><label class="check-row"><input type="checkbox" data-topic-check="ads:contact"> Set up a real, monitored contact channel. The current static Contact page only downloads a feedback note and does not send it.</label></li><li><label class="check-row"><input type="checkbox" data-topic-check="ads:consent"> Before enabling any ad or tracking technology, determine applicable consent and privacy obligations and use the necessary consent tooling. Google requires a certified CMP integrated with IAB TCF for personalized ads to users in the EEA, UK and Switzerland.</label></li><li><label class="check-row"><input type="checkbox" data-topic-check="ads:account"> Obtain publisher approval first. Then set `enabled: true`, your own `ca-pub-…` publisher ID and approved ad slot IDs in `assets/js/ads-config.js`; keep it disabled until the account and consent setup are ready.</label></li><li><label class="check-row"><input type="checkbox" data-topic-check="ads:placement"> Keep ads clearly separated from question text/options, avoid disruptive placements and test the experience on small screens. Ad containers are reserved in the header and between practice items.</label></li><li><label class="check-row"><input type="checkbox" data-topic-check="ads:ads-txt"> Only after approval, replace the ads.txt placeholder with the exact record supplied for your publisher account; never guess or fabricate publisher identifiers.</label></li><li><label class="check-row"><input type="checkbox" data-topic-check="ads:search-console"> Verify the real domain in Google Search Console and Bing Webmaster Tools, submit the generated sitemap, monitor indexing and fix crawl errors. This helps discovery but does not guarantee rankings or visitors.</label></li><li><label class="check-row"><input type="checkbox" data-topic-check="ads:policy"> Check current programme eligibility and content policies, submit the correct site for review, and wait for approval before loading publisher ad code.</label></li><li><label class="check-row"><input type="checkbox" data-topic-check="ads:review"> Re-check the site and disclosures after every content, advertising or analytics change; never encourage invalid clicks or promise ad revenue.</label></li></ol><div class="notice warning"><strong>No promise:</strong> Meeting this checklist does not guarantee account approval, ad serving, search rankings, real traffic or revenue.</div>'),
    }
    for filename, (title, desc, heading, body) in static_pages.items():
        content = f'<nav class="breadcrumbs"><a href="./index.html">Home</a> / {html.escape(heading)}</nav><section class="page-hero compact"><span class="eyebrow">SkillSprint NSCT</span><h1>{html.escape(heading)}</h1></section><section class="content-card">{body}</section>'
        write(filename, page(title, desc, filename, content))

    for program, entries in PROGRAMS.items():
        domain = [next(c for c in COURSES if c["slug"] == slug) for slug, _ in entries]
        rows = "".join(f'<article class="checklist-course"><label class="check-row"><input type="checkbox" data-topic-check="course:{html.escape(c["slug"])}"><strong>{html.escape(c["title"])}</strong></label><p>{html.escape(" · ".join(c["topics"][:3]))}</p></article>' for c in COURSES[:10] + domain)
        fname = f"checklist-{program}.html"
        content = f'<nav class="breadcrumbs"><a href="./index.html">Home</a> / <a href="./study-plans.html">Study plans</a> / {program} checklist</nav><section class="page-hero compact"><span class="eyebrow">Printable · saved locally</span><h1>{program} programme study checklist</h1><p>Core and domain study topics. Suggested topics only; verify the official syllabus with HEC.</p><button class="button" onclick="window.print()">Print this page</button></section><div class="print-checklist">{rows}</div>'
        write(fname, page(f"{program} NSCT Study Checklist | SkillSprint", f"Printable {program} NSCT checklist with ten core courses and three programme-domain courses.", fname, content))

    site_url = SITE_URL.rstrip("/")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {site_url}/sitemap.xml\n")
    urls = ["index.html", "criteria.html", "syllabus.html", "practice.html", "mock.html", "part-b.html", "study-plans.html", "progress.html", "blog.html", "about.html", "contact.html", "privacy.html", "terms.html", "disclaimer.html", "ads-readiness.html"]
    urls += [f'course-{c["slug"]}.html' for c in COURSES]
    urls += [f"checklist-{p}.html" for p in PROGRAMS]
    urls += [f"article-{a[0]}.html" for a in articles]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{site_url}/{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sitemap)
    write("ads.txt", "# Placeholder only. No advertising network is configured.\n")
    write("analytics-config.js", 'window.SKILLSPRINT_ANALYTICS = { enabled: false, provider: "", measurementId: "" };\n')
    write("assets/js/ads-config.js", 'window.SKILLSPRINT_ADS = { enabled: false, publisherId: "", slots: { top: "", content: "" } };\n')
    write("manifest.webmanifest", json.dumps({"name": "SkillSprint NSCT", "short_name": "SkillSprint", "start_url": "./index.html", "scope": "./", "display": "standalone", "background_color": "#f5f7fb", "theme_color": "#173b78", "description": "Free independent NSCT practice"}, indent=2))
    offline_files = ["./", *[f"./{url}" for url in urls],
                     "./assets/css/site.css", "./assets/js/app.js", "./assets/js/ads-config.js",
                     "./assets/data/courses.json", "./assets/data/part-b-scenarios.json",
                     "./manifest.webmanifest", "./favicon.svg"]
    service_worker = f'''const CACHE = "skillsprint-static-v11";
const CORE = {json.dumps(offline_files)};
    self.addEventListener("install", event => event.waitUntil(caches.open(CACHE).then(cache =>
      cache.addAll(CORE.map(path => new Request(new URL(path, self.registration.scope), {{ cache: "reload" }})))
    ).then(() => self.skipWaiting())));
self.addEventListener("activate", event => event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(key => key !== CACHE).map(key => caches.delete(key)))).then(() => self.clients.claim())));
self.addEventListener("fetch", event => {{
  const url = new URL(event.request.url);
  if (event.request.method !== "GET" || url.origin !== self.location.origin) return;
  const cacheRequest = event.request.mode === "navigate" ? new Request(url.origin + url.pathname) : event.request;
      event.respondWith((async () => {{
        const cached = await caches.match(cacheRequest);
        try {{
          const response = await fetch(event.request, {{ cache: "no-cache" }});
          if (response.ok && (event.request.mode === "navigate" || url.pathname.includes("/assets/"))) {{
            const cache = await caches.open(CACHE);
            await cache.put(cacheRequest, response.clone());
          }}
          return response;
        }} catch (error) {{
          if (cached) return cached;
          throw error;
        }}
      }})());
}});
'''
    write("service-worker.js", service_worker)
    write("README.md", """# SkillSprint NSCT

Free, independent, static NSCT preparation site built with HTML, CSS and vanilla JavaScript. No build dependencies, backend, login, analytics or ad scripts.

## Run locally

Serve the folder over HTTP for the interactive site and offline caching; browsers restrict `fetch` and service workers on `file://`. For example, run `python -m http.server 8000`, then open `http://localhost:8000`.

## Deploy

Upload the folder to GitHub Pages, Cloudflare Pages or Netlify. Files use paths relative to the project root and work under a GitHub Pages project subpath. Before public launch, set `SITE_URL` near the top of `scripts/build_site.py` to the deployed site's canonical base URL and rerun the generator so canonical links, social metadata, `sitemap.xml` and `robots.txt` use the real site. For GitHub Pages project sites, include the repository path, for example `https://username.github.io/repository`. To activate ads after publisher approval, fill your publisher ID and top/content ad slot IDs in `assets/js/ads-config.js`, set `enabled: true`, then review the privacy/consent requirements and publish your exact ads.txt record. This local ad-choice UI is not a certified CMP; use a Google-certified TCF CMP when required for your audience. Also re-check official exam details. The Contact page creates a local feedback-note download; connect a monitored contact channel if one is available. Do not activate analytics without separately reviewing consent and privacy disclosures.

## Content

`scripts/build_site.py` generates the pages, course catalog and one JSON question file per unique course. Each Phase 2 file contains five sample questions only. Course topics are suggested study aids, not an official syllabus. Run `python scripts/build_site.py` after editing generator content.

## Phase 2 scope

There are 10 core and 29 unique domain sets (Computer Architecture is shared by CS and CE), 39 JSON files and 195 original sample records. Future 100-question banks are not included.

## Advertising setup

Ads are disabled until publisher approval and consent requirements are ready. Configure your own publisher ID and approved header/content slot IDs in `assets/js/ads-config.js`; never invent these values. The client-side ad choice is not a certified CMP. For personalized Google ads to EEA, UK or Switzerland users, implement a Google-certified CMP integrated with TCF as required by Google policy. Add only the exact publisher `ads.txt` record issued to your account. No traffic, approval or revenue is guaranteed.
""")

if __name__ == "__main__":
    generate()
