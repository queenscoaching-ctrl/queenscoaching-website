"""Builds QueensCoaching course pages from one shared template.
Usage: python3 make_course_pages.py <site_folder>
To add a course page later: add an entry to COURSES and re-run.
"""
import json, sys, os, html

SITE = "https://queenscoaching.ca"
FORM = "https://docs.google.com/forms/d/e/1FAIpQLSfSMPITgPyIUz1aoePzP-xrCxtcTHLrMQD9j2fo_-lP_f5hBA/viewform"

COURSES = [
    {
        "slug": "sch4u-chemistry-tutor-ottawa",
        "guides": [("Taking SCH4U online or in summer school?", "/sch4u-online-course-help/"), ("SCH3U vs SCH4U", "/sch3u-vs-sch4u/"), ("Chemistry tutor in Ottawa", "/chemistry-tutor-ottawa/"), ("Grade 12 courses for university", "/grade-12-courses-for-university-ontario/"), ("How the top 6 average works", "/top-6-average-ontario-university/"), ("Online Chemistry tutor", "/online-chemistry-tutor-ontario/")],
                "code": "SCH4U", "short": "Grade 12 Chemistry",
        "title": "SCH4U Chemistry Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 12 Chemistry (SCH4U) tutoring in Ottawa and online. Every unit from organic chemistry to electrochemistry, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 12 Chemistry (SCH4U) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 SCH4U coaching that closes Grade 11 gaps while covering every unit, from organic chemistry to electrochemistry. Notes and stationery included.",
        "facts": [("Course", "Chemistry, Grade 12, University Preparation"), ("Prerequisite", "SCH3U, Grade 11 Chemistry"), ("Units", "5 strands, from organic to electrochemistry"), ("Needed for", "Many health science, life science and engineering programs"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Organic Chemistry", "Naming, functional groups, reactions and polymers.", "bonding and molecular shape"),
            ("Structure & Properties", "Atomic models, electron configuration, intermolecular forces.", "periodic trends"),
            ("Energy Changes & Rates", "Enthalpy, Hess's law, calorimetry and reaction rates.", "unit conversions and algebra"),
            ("Chemical Systems & Equilibrium", "Le Châtelier's principle, K values, acids, bases and pH.", "stoichiometry and the mole"),
            ("Electrochemistry", "Oxidation-reduction, galvanic and electrolytic cells.", "balancing equations"),
        ],
        "plus": "Unit test and final exam prep, lab report writing, and optional Waterloo Chem 13 News Exam practice.",
        "gap_line": "Most SCH4U struggles trace back to a Grade 11 skill, like the mole or balancing equations. We find those gaps in the free assessment and close them as we go.",
        "faq": [
            ("Is SCH4U hard?", "It is one of the most demanding Grade 12 courses, mostly because it builds on SCH3U skills. With the basics rebuilt, it becomes very manageable."),
            ("Do I need SCH4U for university?", "Many Ontario health science, life science and engineering programs require it. Check each program's admission requirements, and we can help you plan."),
            ("When should we start tutoring?", "Ideally at the start of the semester, or in the summer before. We also help students who join mid-course to catch up before the final exam."),
            ("Can you help with online or summer school SCH4U?", "Yes. We follow the same Ontario curriculum whether your child takes SCH4U in day school, summer school or online."),
        ],
        "related": [("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SBI4U", "Grade 12 Biology", "/sbi4u-biology-tutor-ottawa/"), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/")],
    },
    {
        "slug": "sch3u-chemistry-tutor-ottawa",
        "guides": [("How to do stoichiometry", "/how-to-do-stoichiometry/"), ("How to balance chemical equations", "/how-to-balance-chemical-equations/"), ("Is SCH3U hard?", "/is-sch3u-hard/"), ("SCH3U vs SCH4U", "/sch3u-vs-sch4u/"), ("Chemistry tutor in Ottawa", "/chemistry-tutor-ottawa/")],
                "code": "SCH3U", "short": "Grade 11 Chemistry",
        "title": "SCH3U Chemistry Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 11 Chemistry (SCH3U) tutoring in Ottawa and online. Master bonding, reactions, the mole, solutions and gases, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 11 Chemistry (SCH3U) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 SCH3U coaching for a student's first real chemistry course. We build the foundation that Grade 12 Chemistry and university depend on. Notes and stationery included.",
        "facts": [("Course", "Chemistry, Grade 11, University Preparation"), ("Prerequisite", "SNC2D, Grade 10 Science (academic)"), ("Units", "5 strands, from bonding to gases"), ("Leads to", "SCH4U, Grade 12 Chemistry"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Matter, Chemical Trends & Bonding", "Atomic structure, the periodic table, ionic and covalent bonds.", "Grade 10 atoms and ions"),
            ("Chemical Reactions", "Reaction types, writing and balancing equations.", "chemical formulas and naming"),
            ("Quantities in Chemical Reactions", "The mole, molar mass, stoichiometry and percentage yield.", "ratios, fractions and unit conversions"),
            ("Solutions & Solubility", "Concentration, dilution, solubility and acids and bases.", "rearranging formulas"),
            ("Gases & Atmospheric Chemistry", "Gas laws, the ideal gas law and air quality.", "algebra with several variables"),
        ],
        "plus": "Unit test and final exam prep, lab report writing, and optional Waterloo Avogadro Exam practice.",
        "gap_line": "SCH3U is where many students first meet the mole and stoichiometry. Most struggles trace back to fractions, ratios or algebra, so we check those in the free assessment and fix them as we go.",
        "faq": [
            ("Is SCH3U hard?", "It is a big step up from Grade 10 Science because of the math involved. Students who get help with the mole and stoichiometry early usually do well."),
            ("Do I need SCH3U?", "SCH3U is the prerequisite for SCH4U, which many Ontario health science, life science and engineering programs require."),
            ("When should we start tutoring?", "At the start of the course, or before the Quantities in Chemical Reactions unit, where most students first struggle."),
            ("Can you help with online or summer school SCH3U?", "Yes. We follow the same Ontario curriculum whether your child takes SCH3U in day school, summer school or online."),
        ],
        "related": [("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SBI3U", "Grade 11 Biology", "/sbi3u-biology-tutor-ottawa/"), ("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("SPH3U", "Grade 11 Physics", None), ("SNC2D", "Grade 10 Science", None)],
    },
    {
        "slug": "sbi4u-biology-tutor-ottawa",
        "guides": [("Is SBI4U hard?", "/is-sbi4u-hard/"), ("Online Biology tutor", "/online-biology-tutor-ontario/"), ("Grade 12 courses for university", "/grade-12-courses-for-university-ontario/"), ("How the top 6 average works", "/top-6-average-ontario-university/"), ("How to prepare for January exams", "/how-to-prepare-for-january-exams/")],
        "code": "SBI4U", "short": "Grade 12 Biology",
        "crumb_name": "Biology", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 12 · University",
        "title": "SBI4U Biology Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 12 Biology (SBI4U) tutoring in Ottawa and online. Biochemistry, metabolism, genetics, homeostasis and population dynamics, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 12 Biology (SBI4U) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 SBI4U coaching for students heading into health science, life science and nursing programs. We make the big ideas stick and the details easy to remember. Notes and stationery included.",
        "facts": [("Course", "Biology, Grade 12, University Preparation"), ("Prerequisite", "SBI3U, Grade 11 Biology"), ("Units", "5 strands, from biochemistry to population dynamics"), ("Needed for", "Many health science, life science and nursing programs"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Biochemistry", "Biological molecules, enzymes and how cell membranes work.", "Grade 11 Chemistry basics: bonding and functional groups"),
            ("Metabolic Processes", "Cellular respiration and photosynthesis, step by step.", "energy and chemical reaction basics"),
            ("Molecular Genetics", "DNA replication, protein synthesis, gene regulation and biotechnology.", "Grade 11 genetics and cell division"),
            ("Homeostasis", "The nervous, endocrine and excretory systems and feedback loops.", "Grade 11 body systems"),
            ("Population Dynamics", "Population growth, carrying capacity and human impact.", "reading graphs and working with data"),
        ],
        "plus": "Unit test and final exam prep, lab report writing, and help with diagrams and long-answer questions.",
        "gap_line": "SBI4U has a lot of detail, and much of it builds on Grade 11 Biology and Chemistry. We check those foundations in the free assessment, then teach memory techniques and clear summaries so students can recall it all on test day.",
        "faq": [
            ("Is SBI4U hard?", "It is content-heavy rather than math-heavy. Students who organize the material well and practise applying it usually do very well."),
            ("Do I need SBI4U for university?", "Many Ontario health science, life science, kinesiology and nursing programs require it. Check each program's admission requirements, and we can help you plan."),
            ("Does SBI4U need Chemistry?", "SBI4U builds on SBI3U, and the Biochemistry and Metabolism units use Grade 11 Chemistry ideas. We fill any Chemistry gaps as we go."),
            ("Can you help with online or summer school SBI4U?", "Yes. We follow the same Ontario curriculum whether your child takes SBI4U in day school, summer school or online."),
        ],
        "related": [("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SBI3U", "Grade 11 Biology", "/sbi3u-biology-tutor-ottawa/"), ("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/")],
    },
    {
        "slug": "mpm2d-math-tutor-ottawa",
        "guides": [("MPM2D vs MFM2P", "/mpm2d-vs-mfm2p/"), ("Exponent laws explained", "/exponent-laws-guide/"), ("Math tutor in Ottawa", "/math-tutor-ottawa/"), ("Online Math tutor", "/online-math-tutor-ontario/")],
        "code": "MPM2D", "short": "Grade 10 Math",
        "crumb_name": "Math", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 10 · Advanced (academic)",
        "unit_label": "Strand",
        "title": "MPM2D Grade 10 Math Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 10 Academic Math (MPM2D) tutoring in Ottawa and online. Quadratics, analytic geometry and trigonometry, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 10 Math (MPM2D) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 MPM2D coaching for Grade 10 Advanced (academic) Math. We fix Grade 9 gaps while covering quadratics, analytic geometry and trigonometry. Notes and stationery included.",
        "facts": [("Course", "Principles of Mathematics, Grade 10, Academic"), ("Prerequisite", "MTH1W, Grade 9 Math"), ("Strands", "Quadratics, analytic geometry, trigonometry"), ("Leads to", "MCR3U, Grade 11 Functions"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Quadratic Relations", "Graphing parabolas, expanding, factoring and solving quadratic equations.", "integers, exponents and Grade 9 algebra"),
            ("Analytic Geometry", "Linear systems, distance, midpoint and properties of shapes on the grid.", "slope and equations of lines"),
            ("Trigonometry", "Similar triangles, the primary trig ratios and the sine and cosine laws.", "ratios, proportions and rearranging formulas"),
        ],
        "plus": "Unit test and final exam prep, plus a head start on MCR3U so Grade 11 Functions feels familiar.",
        "gap_line": "MPM2D is where algebra becomes essential. Most struggles come from Grade 9 skills like integers, exponents or solving equations, so we check those in the free assessment and close the gaps as we go.",
        "faq": [
            ("What is the difference between MPM2D and MFM2P?", "MPM2D is the academic (Advanced) Grade 10 Math course and leads to MCR3U. MFM2P is the applied (Basic) course with more hands-on problems. We tutor both."),
            ("Is MPM2D hard?", "It is a big step up in algebra, especially factoring and quadratics. With strong Grade 9 foundations, most students do well."),
            ("Why does MPM2D matter?", "It is the usual prerequisite for MCR3U, Grade 11 Functions, which leads to the Grade 12 university math courses."),
            ("When should we start tutoring?", "At the start of the semester, or as soon as factoring or quadratics feel shaky. Early help is much easier than catching up."),
        ],
        "related": [("MTH1W", "Grade 9 Math", "/mth1w-grade-9-math-tutor-ottawa/"), ("MFM2P", "Grade 10 Basic Math", None), ("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("SNC2D", "Grade 10 Science", None), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/")],
    },
    {
        "slug": "mth1w-grade-9-math-tutor-ottawa",
        "guides": [("Preparing for EQAO Grade 9 Math", "/how-to-prepare-for-eqao-grade-9-math/"), ("MPM2D vs MFM2P", "/mpm2d-vs-mfm2p/"), ("Exponent laws explained", "/exponent-laws-guide/"), ("Math tutor in Ottawa", "/math-tutor-ottawa/"), ("How to prepare for January exams", "/how-to-prepare-for-january-exams/")],
        "code": "MTH1W", "short": "Grade 9 Math",
        "crumb_name": "Math", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 9 · EQAO prep included",
        "unit_label": "Strand",
        "title": "MTH1W Grade 9 Math Tutor & EQAO Prep in Ottawa | QueensCoaching",
        "desc": "1-on-1 Grade 9 Math (MTH1W) tutoring and EQAO prep in Ottawa and online. Number, algebra, data, geometry and financial literacy, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 9 Math (MTH1W) Tutor & EQAO Prep in Ottawa & Online",
        "intro": "Personalized 1-on-1 MTH1W coaching for Ontario's Grade 9 de-streamed Math course, including preparation for the EQAO Grade 9 Math assessment. We build the foundation every later math course depends on.",
        "facts": [("Course", "Mathematics, Grade 9, de-streamed"), ("Assessment", "EQAO Grade 9 Math, written online, worth 20% of the final mark"), ("Strands", "Number, algebra, data, geometry and measurement, financial literacy"), ("Leads to", "MPM2D (academic) or MFM2P (applied)"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Number", "Rational numbers, powers and exponent rules, and proportional reasoning.", "fractions, decimals and percentages"),
            ("Algebra", "Expressions, equations, linear relations and coding.", "order of operations and integers"),
            ("Data", "Collecting, displaying and analysing data, and making predictions.", "reading graphs and tables"),
            ("Geometry & Measurement", "Area, volume, angle relationships and optimization.", "formulas and units of measure"),
            ("Financial Literacy", "Budgets, interest and smart money decisions.", "percentages and rates"),
        ],
        "plus": "EQAO Grade 9 Math practice in the online format, plus unit test and final exam prep.",
        "gap_line": "Grade 9 Math brings together everything from elementary school. Gaps in fractions, integers or percentages show up fast, so we check them in the free assessment and fix them while teaching MTH1W.",
        "faq": [
            ("Does EQAO count toward my child's mark?", "Yes. Starting in the 2026–27 school year, EQAO Grade 9 Math is worth 20% of the final MTH1W mark. We prepare students for its online format."),
            ("What does de-streamed mean?", "Since 2021, all Ontario Grade 9 students take the same math course, MTH1W, instead of choosing academic or applied."),
            ("What comes after MTH1W?", "Most students take MPM2D (academic) in Grade 10, which leads to university math. Others take MFM2P (applied). We help you choose."),
            ("When should we start tutoring?", "Ideally at the start of Grade 9, or in the summer after Grade 8 to strengthen the basics before high school."),
        ],
        "related": [("MPM2D", "Grade 10 Math", "/mpm2d-math-tutor-ottawa/"), ("MFM2P", "Grade 10 Basic Math", None), ("SNC1W", "Grade 9 Science", None), ("SNC2D", "Grade 10 Science", None), ("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/")],
    },
    {
        "slug": "mhf4u-advanced-functions-tutor-ottawa",
        "guides": [("Is MHF4U hard?", "/is-mhf4u-hard/"), ("Taking MHF4U online or in summer school?", "/mhf4u-online-course-help/"), ("Is MCV4U hard?", "/is-mcv4u-hard/"), ("Exponent laws explained", "/exponent-laws-guide/"), ("Online Math tutor", "/online-math-tutor-ontario/"), ("Math tutor in Ottawa", "/math-tutor-ottawa/")],
                "code": "MHF4U", "short": "Advanced Functions",
        "crumb_name": "Math", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 12 · University",
        "unit_label": "Strand",
        "title": "MHF4U Advanced Functions Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 12 Advanced Functions (MHF4U) tutoring in Ottawa and online. Logarithms, trigonometry, polynomial and rational functions, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Advanced Functions (MHF4U) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 MHF4U coaching for the Grade 12 math course most university programs ask for. We close Grade 11 Functions gaps while covering every strand. Notes and stationery included.",
        "facts": [("Course", "Advanced Functions, Grade 12, University Preparation"), ("Prerequisite", "MCR3U, Grade 11 Functions (or MCT4C)"), ("Strands", "Exponential and logarithmic, trigonometric, polynomial and rational, characteristics of functions"), ("Needed for", "Many engineering, math, science, computer science and business programs"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Exponential & Logarithmic Functions", "Logarithms, the laws of logarithms, and solving exponential and logarithmic equations.", "exponent rules and MCR3U exponential functions"),
            ("Trigonometric Functions", "Radian measure, graphs of trig functions, identities and trig equations.", "the unit circle, special triangles and trig ratios"),
            ("Polynomial & Rational Functions", "Graphing polynomial and rational functions, the factor theorem, and inequalities.", "factoring and dividing polynomials"),
            ("Characteristics of Functions", "Rates of change, combining and composing functions, and modelling real situations.", "function notation and transformations"),
        ],
        "plus": "Unit test and final exam prep, a head start on MCV4U, and optional Waterloo Euclid Contest practice.",
        "gap_line": "MHF4U moves fast and assumes Grade 11 Functions is solid. Most struggles trace back to factoring, exponent rules or trig ratios, so we check those in the free assessment and close the gaps as we go.",
        "faq": [
            ("Is MHF4U hard?", "It is a step up from MCR3U, with new ideas like logarithms and radians. Students with strong algebra and a steady practice routine usually do well."),
            ("Do I need MHF4U for university?", "Many Ontario engineering, math, science, computer science and business programs require it, and many also require MCV4U. Check each program's admission requirements, and we can help you plan."),
            ("Can MHF4U and MCV4U be taken at the same time?", "Yes. The Ontario curriculum says MHF4U must be taken before or at the same time as MCV4U, though many students find it easier to finish Advanced Functions first. We tutor both."),
            ("Can you help with online or summer school MHF4U?", "Yes. We follow the same Ontario curriculum whether your child takes MHF4U in day school, summer school or online."),
        ],
        "related": [("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("MDM4U", "Data Management", None)],
    },
    {
        "slug": "mcv4u-calculus-vectors-tutor-ottawa",
        "guides": [("Taking MCV4U online or in summer school?", "/mcv4u-online-course-help/"), ("Is MCV4U hard?", "/is-mcv4u-hard/"), ("Is MHF4U hard?", "/is-mhf4u-hard/"), ("Grade 12 courses for university", "/grade-12-courses-for-university-ontario/"), ("How the top 6 average works", "/top-6-average-ontario-university/"), ("Online Math tutor", "/online-math-tutor-ontario/"), ("Math tutor in Ottawa", "/math-tutor-ottawa/")],
        "code": "MCV4U", "short": "Calculus & Vectors",
        "crumb_name": "Math", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 12 · University",
        "unit_label": "Strand",
        "title": "MCV4U Calculus & Vectors Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 12 Calculus and Vectors (MCV4U) tutoring in Ottawa and online. Rates of change, derivatives, optimization, vectors, lines and planes, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Calculus & Vectors (MCV4U) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 MCV4U coaching for students heading into engineering, math and science. We make calculus make sense and rebuild the algebra and trig it relies on. Notes and stationery included.",
        "facts": [("Course", "Calculus and Vectors, Grade 12, University Preparation"), ("Prerequisite", "MHF4U, Advanced Functions (before or at the same time)"), ("Strands", "Rate of change, derivatives and their applications, geometry and algebra of vectors"), ("Needed for", "Many engineering, math, physical science and business programs"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Rate of Change", "Limits, instantaneous rates of change and the definition of the derivative.", "slope, function notation and MHF4U rates of change"),
            ("Derivatives & Their Applications", "Derivative rules, curve sketching and optimization problems.", "factoring and algebra with exponents"),
            ("Geometry & Algebra of Vectors", "Vectors in two and three dimensions, dot and cross products, and lines and planes in space.", "trigonometry and solving linear systems"),
        ],
        "plus": "Unit test and final exam prep, word-problem strategies, and optional Waterloo Euclid Contest practice.",
        "gap_line": "Calculus itself is often the easy part. Most MCV4U marks are lost on algebra, exponents and trig, so we check those in the free assessment and fix them while teaching the course.",
        "faq": [
            ("Is MCV4U hard?", "It is often seen as the most challenging Grade 12 math course, because it brings together everything from earlier math. With the algebra rebuilt, it becomes very manageable."),
            ("Do I need MCV4U for university?", "Many Ontario engineering programs and many math, physical science and business programs require it. Check each program's admission requirements, and we can help you plan."),
            ("Should my child take MHF4U before MCV4U?", "The curriculum allows MHF4U to be taken before or at the same time as MCV4U. Many students find it easier to take Advanced Functions first. We can help you decide."),
            ("When should we start tutoring?", "Ideally at the start of the semester, or in the summer before. Early help with limits and derivative rules makes the rest of the course much smoother."),
        ],
        "related": [("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("MDM4U", "Data Management", None)],
    },
    {
        "slug": "sph4u-physics-tutor-ottawa",
        "guides": [("Is SPH4U hard?", "/is-sph4u-hard/"), ("Online Physics tutor", "/online-physics-tutor-ontario/"), ("Physics tutor in Ottawa", "/physics-tutor-ottawa/"), ("Grade 12 courses for university", "/grade-12-courses-for-university-ontario/")],
        "code": "SPH4U", "short": "Grade 12 Physics",
        "crumb_name": "Physics", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 12 · University",
        "title": "SPH4U Physics Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 12 Physics (SPH4U) tutoring in Ottawa and online. Dynamics, energy and momentum, fields, the wave nature of light and modern physics, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 12 Physics (SPH4U) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 SPH4U coaching for students heading into engineering and the physical sciences. We turn formulas into understanding and rebuild the math behind them. Notes and stationery included.",
        "facts": [("Course", "Physics, Grade 12, University Preparation"), ("Prerequisite", "SPH3U, Grade 11 Physics"), ("Units", "5 strands, from dynamics to modern physics"), ("Needed for", "Many engineering and physical science programs"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Dynamics", "Motion in two dimensions, forces, friction and uniform circular motion.", "vectors, trig ratios and SPH3U kinematics"),
            ("Energy & Momentum", "Work, energy, momentum, impulse and collisions.", "rearranging formulas and solving equations"),
            ("Gravitational, Electric & Magnetic Fields", "Field theory, orbits, Coulomb's law and charged particles in fields.", "scientific notation and working with units"),
            ("The Wave Nature of Light", "Interference, diffraction, polarization and the wave model of light.", "SPH3U waves and sound"),
            ("Revolutions in Modern Physics", "An introduction to quantum mechanics and special relativity.", "exponents, square roots and unit conversions"),
        ],
        "plus": "Unit test and final exam prep, lab report writing, and optional Waterloo Sir Isaac Newton (SIN) Exam practice.",
        "gap_line": "SPH4U uses algebra, trigonometry and vectors in almost every question. Most struggles trace back to those math skills or to Grade 11 Physics, so we check them in the free assessment and fix them as we go.",
        "faq": [
            ("Is SPH4U hard?", "It is one of the more demanding Grade 12 courses because it combines ideas with a lot of math. Students who practise problem solving step by step usually do well."),
            ("Do I need SPH4U for university?", "Many Ontario engineering programs and many physical science programs require it. Check each program's admission requirements, and we can help you plan."),
            ("How much math is in SPH4U?", "A lot. It uses algebra, trigonometry and vectors throughout. Taking MHF4U alongside helps, and we fill any math gaps as we go."),
            ("Can you help with online or summer school SPH4U?", "Yes. We follow the same Ontario curriculum whether your child takes SPH4U in day school, summer school or online."),
        ],
        "related": [("SPH3U", "Grade 11 Physics", None), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SPH4C", "College Physics", None)],
    },
    {
        "slug": "sch4c-college-chemistry-tutor-ottawa",
        "guides": [("How to balance chemical equations", "/how-to-balance-chemical-equations/"), ("Chemistry tutor in Ottawa", "/chemistry-tutor-ottawa/")],
        "code": "SCH4C", "short": "Grade 12 College Chemistry",
        "badge": "Grade 12 · College",
        "title": "SCH4C College Chemistry Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 12 College Chemistry (SCH4C) tutoring in Ottawa and online. Qualitative analysis, organic compounds, electrochemistry, chemical calculations and the environment, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 12 College Chemistry (SCH4C) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 SCH4C coaching for students heading into college health, science and technology programs. We make chemistry practical and rebuild the Grade 10 basics it depends on. Notes and stationery included.",
        "facts": [("Course", "Chemistry, Grade 12, College Preparation"), ("Prerequisite", "SNC2D or SNC2P, Grade 10 Science"), ("Units", "5 strands, from qualitative analysis to the environment"), ("Needed for", "Many college health, science and technology programs"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Matter & Qualitative Analysis", "Properties of matter, bonding, and identifying substances with lab tests.", "Grade 10 atoms, ions and naming"),
            ("Organic Chemical Compounds", "Hydrocarbons, functional groups and organic compounds in everyday products.", "chemical formulas and bonding"),
            ("Electrochemistry", "Oxidation-reduction reactions, cells, batteries and corrosion.", "balancing equations"),
            ("Chemical Calculations", "The mole, molar mass, solution concentration and stoichiometry.", "ratios, fractions and unit conversions"),
            ("Chemistry in the Environment", "Air and water quality, pollutants and how chemistry affects the environment.", "reading data tables and graphs"),
        ],
        "plus": "Unit test and final exam prep, lab report writing, and help with the math in chemical calculations.",
        "gap_line": "SCH4C does not require Grade 11 Chemistry, so it relies directly on Grade 10 Science. Most struggles come from naming compounds, balancing equations or the math in calculations, so we check those in the free assessment and fix them as we go.",
        "faq": [
            ("What is the difference between SCH4C and SCH4U?", "SCH4C is the college preparation course and does not require Grade 11 Chemistry. SCH4U is the university preparation course and requires SCH3U. We tutor both."),
            ("Do I need SCH4C for college?", "Many Ontario college programs in health, nursing, science and technology list Grade 12 chemistry as a requirement or recommendation. Check each program's admission requirements, and we can help you plan."),
            ("Is SCH4C hard?", "It is more hands-on than SCH4U, but the Chemical Calculations strand uses math that many students find tricky. Early help there makes a big difference."),
            ("Can you help with online or summer school SCH4C?", "Yes. We follow the same Ontario curriculum whether your child takes SCH4C in day school, summer school or online."),
        ],
        "related": [("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SBI3C", "College Biology", None), ("MAP4C", "College Tech Math", None), ("SPH4C", "College Physics", None)],
    },
    {
        "slug": "sbi3u-biology-tutor-ottawa",
        "guides": [("Is SBI3U hard?", "/is-sbi3u-hard/"), ("Biology tutor in Ottawa", "/biology-tutor-ottawa/"), ("Online Biology tutor", "/online-biology-tutor-ontario/"), ("Is SBI4U hard?", "/is-sbi4u-hard/")],
        "code": "SBI3U", "short": "Grade 11 Biology",
        "crumb_name": "Biology", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 11 · University",
        "title": "SBI3U Biology Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 11 Biology (SBI3U) tutoring in Ottawa and online. Diversity, evolution, genetics, animal systems and plants, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 11 Biology (SBI3U) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 SBI3U coaching for a student's first full biology course. We build the study habits and foundations that Grade 12 Biology and health science programs depend on. Notes and stationery included.",
        "facts": [("Course", "Biology, Grade 11, University Preparation"), ("Prerequisite", "SNC2D, Grade 10 Science (academic)"), ("Units", "5 strands, from diversity of living things to plants"), ("Leads to", "SBI4U, Grade 12 Biology"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Diversity of Living Things", "Classification, taxonomy, and the features of microorganisms, plants and animals.", "Grade 9 and 10 cell and ecosystem basics"),
            ("Evolution", "Natural selection, the evidence for evolution and how new species form.", "reading diagrams and data"),
            ("Genetic Processes", "Meiosis, Mendelian genetics, Punnett squares and genetic technologies.", "Grade 10 cell division"),
            ("Animals: Structure & Function", "The digestive, respiratory and circulatory systems and how they work together.", "Grade 10 tissues, organs and systems"),
            ("Plants: Anatomy, Growth & Function", "Plant structures, transport, growth and why plants matter.", "photosynthesis and ecosystem basics"),
        ],
        "plus": "Unit test and final exam prep, lab report writing, and help with diagrams and long-answer questions.",
        "gap_line": "SBI3U introduces a lot of new vocabulary at once. We check Grade 10 Science foundations in the free assessment, then teach clear summaries and memory techniques so students can recall and apply it all on test day.",
        "faq": [
            ("Is SBI3U hard?", "It is content-heavy rather than math-heavy, with many new terms. Students who review regularly and practise applying ideas usually do well."),
            ("Do I need SBI3U?", "SBI3U is the prerequisite for SBI4U, which many Ontario health science, life science and nursing programs require."),
            ("What is the difference between SBI3U and SBI3C?", "SBI3U is the university preparation course and leads to SBI4U. SBI3C is the college preparation course. We tutor both."),
            ("When should we start tutoring?", "At the start of the course, or before the Genetic Processes unit, where many students first need extra help."),
        ],
        "related": [("SBI4U", "Grade 12 Biology", "/sbi4u-biology-tutor-ottawa/"), ("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SBI3C", "College Biology", None), ("SNC2D", "Grade 10 Science", None), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/")],
    },
    {
        "slug": "mcr3u-functions-tutor-ottawa",
        "guides": [("Is MCR3U hard?", "/is-mcr3u-hard/"), ("MCR3U vs MCF3M", "/mcr3u-vs-mcf3m/"), ("Is MHF4U hard?", "/is-mhf4u-hard/"), ("Exponent laws explained", "/exponent-laws-guide/"), ("Math tutor in Ottawa", "/math-tutor-ottawa/")],
                "code": "MCR3U", "short": "Grade 11 Functions",
        "crumb_name": "Math", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 11 · University",
        "unit_label": "Strand",
        "title": "MCR3U Grade 11 Functions Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 11 Functions (MCR3U) tutoring in Ottawa and online. Characteristics of functions, exponential, discrete and trigonometric functions, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 11 Functions (MCR3U) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 MCR3U coaching for the course that opens the door to Grade 12 university math. We fix Grade 10 gaps while covering every strand. Notes and stationery included.",
        "facts": [("Course", "Functions, Grade 11, University Preparation"), ("Prerequisite", "MPM2D, Grade 10 Math (academic)"), ("Strands", "Characteristics of functions, exponential, discrete and trigonometric functions"), ("Leads to", "MHF4U Advanced Functions, then MCV4U"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Characteristics of Functions", "Function notation, domain and range, inverses, transformations and rational expressions.", "factoring and MPM2D quadratics"),
            ("Exponential Functions", "Exponent laws, graphing exponential functions, and growth and decay.", "exponent rules and fractions"),
            ("Discrete Functions", "Sequences and series, recursion, Pascal's triangle and financial applications.", "patterns, percentages and order of operations"),
            ("Trigonometric Functions", "Special angles, trig identities, the sine and cosine laws, and sinusoidal functions.", "Grade 10 trigonometry and similar triangles"),
        ],
        "plus": "Unit test and final exam prep, plus a head start on MHF4U so Grade 12 math feels familiar.",
        "gap_line": "MCR3U is where algebra skills are tested hardest. Most struggles come from Grade 10 factoring, exponents or trig, so we check those in the free assessment and close the gaps as we go.",
        "faq": [
            ("Is MCR3U hard?", "Many students find it the biggest jump in high school math, because it is more abstract than Grade 10. With strong algebra foundations, most students do well."),
            ("Why does MCR3U matter?", "It is the prerequisite for MHF4U, Advanced Functions, which many university programs require, and MHF4U leads to MCV4U."),
            ("What is the difference between MCR3U and MCF3M?", "MCR3U is the university preparation course that leads to MHF4U. MCF3M is the university/college course with more applied topics. We can help you choose."),
            ("When should we start tutoring?", "At the start of the semester, or as soon as functions or factoring feel shaky. Early help is much easier than catching up."),
        ],
        "related": [("MPM2D", "Grade 10 Math", "/mpm2d-math-tutor-ottawa/"), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("SPH3U", "Grade 11 Physics", None), ("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/")],
    },
    {
        "slug": "sph3u-physics-tutor-ottawa",
        "guides": [("Physics tutor in Ottawa", "/physics-tutor-ottawa/"), ("Online Physics tutor", "/online-physics-tutor-ontario/"), ("Is SPH4U hard?", "/is-sph4u-hard/")],
        "code": "SPH3U", "short": "Grade 11 Physics",
        "crumb_name": "Physics", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 11 · University",
        "title": "SPH3U Physics Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 11 Physics (SPH3U) tutoring in Ottawa and online. Kinematics, forces, energy, waves and sound, electricity and magnetism, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 11 Physics (SPH3U) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 SPH3U coaching for a student's first full physics course. We make the ideas click and rebuild the math behind every formula. Notes and stationery included.",
        "facts": [("Course", "Physics, Grade 11, University Preparation"), ("Prerequisite", "SNC2D, Grade 10 Science"), ("Units", "5 strands, from kinematics to electricity"), ("Leads to", "SPH4U, Grade 12 Physics"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Kinematics", "Distance, displacement, velocity, acceleration and motion graphs.", "slope, graphing and rearranging formulas"),
            ("Forces", "Newton's laws, free-body diagrams, friction and net force.", "vectors and basic trigonometry"),
            ("Energy & Society", "Work, kinetic and potential energy, power and efficiency.", "substituting into formulas and units"),
            ("Waves & Sound", "Wave properties, the speed of sound, resonance and interference.", "ratios and scientific notation"),
            ("Electricity & Magnetism", "Current, voltage, resistance, circuits and electromagnetism.", "Grade 9 electricity and algebra"),
        ],
        "plus": "Unit test and final exam prep, lab report writing, and optional Waterloo Sir Isaac Newton (SIN) Exam practice.",
        "gap_line": "SPH3U is where many students first meet physics formulas every day. Most struggles trace back to algebra, graphing or trig ratios, so we check those in the free assessment and fix them as we go.",
        "faq": [
            ("Is SPH3U hard?", "It is a step up from Grade 10 Science because almost every question uses algebra. Students who practise free-body diagrams and formula rearranging early usually do well."),
            ("Do I need SPH3U?", "SPH3U is the prerequisite for SPH4U, which many Ontario engineering and physical science programs require."),
            ("When should we start tutoring?", "At the start of the course, or before the Forces unit, where vectors and free-body diagrams first appear."),
            ("Can you help with online or summer school SPH3U?", "Yes. We follow the same Ontario curriculum whether your child takes SPH3U in day school, summer school or online."),
        ],
        "related": [("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SBI3U", "Grade 11 Biology", "/sbi3u-biology-tutor-ottawa/"), ("SNC2D", "Grade 10 Science", None)],
    },
    {
        "slug": "snc2d-grade-10-science-tutor-ottawa",
        "guides": [("How to balance chemical equations", "/how-to-balance-chemical-equations/"), ("Is SCH3U hard?", "/is-sch3u-hard/"), ("Grade 12 courses for university", "/grade-12-courses-for-university-ontario/")],
        "code": "SNC2D", "short": "Grade 10 Science",
        "crumb_name": "Science", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 10 · Academic",
        "unit_label": "Strand",
        "title": "SNC2D Grade 10 Science Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 10 Academic Science (SNC2D) tutoring in Ottawa and online. Tissues and systems, chemical reactions, climate change, and light and optics, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 10 Science (SNC2D) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 SNC2D coaching for the Grade 10 Academic Science course that leads to Grade 11 Chemistry, Biology and Physics. We fix Grade 9 gaps while covering all four strands. Notes and stationery included.",
        "facts": [("Course", "Science, Grade 10, Academic"), ("Prerequisite", "Grade 9 Science (SNC1W)"), ("Strands", "Biology, chemistry, earth and space science, physics"), ("Leads to", "SBI3U, SCH3U and SPH3U in Grade 11"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Biology: Tissues, Organs & Systems", "Cell division, cell specialization, and the tissues, organs and systems of plants and animals.", "Grade 8 and 9 cell basics and microscope skills"),
            ("Chemistry: Chemical Reactions", "Naming compounds, writing and balancing equations, reaction types, and acids and bases.", "Grade 9 atoms, ions and the periodic table"),
            ("Earth & Space Science: Climate Change", "The greenhouse effect, what affects climate, and reading climate evidence and data.", "reading graphs and data tables"),
            ("Physics: Light & Geometric Optics", "Reflection, refraction, mirrors, lenses, ray diagrams and the lens and magnification equations.", "rearranging formulas, ratios and measuring angles"),
        ],
        "plus": "Unit test and final exam prep, lab report writing, and a head start on Grade 11 Chemistry, Biology and Physics.",
        "gap_line": "SNC2D is the first science course with real equations to balance and formulas to rearrange. Most struggles trace back to Grade 9 atoms and ions or to basic algebra, so we check those in the free assessment and fix them as we go.",
        "faq": [
            ("Is SNC2D hard?", "It is a step up from Grade 9 because of the chemistry and optics units, which use naming rules, balancing and formulas. Students with solid Grade 9 basics and regular practice usually do well."),
            ("Why does SNC2D matter?", "SNC2D is the usual prerequisite for Grade 11 University Biology (SBI3U), Chemistry (SCH3U) and Physics (SPH3U), which lead to the Grade 12 sciences many university programs require."),
            ("What is the difference between SNC2D and SNC2P?", "SNC2D is the academic Grade 10 Science course and leads to the Grade 11 university sciences. SNC2P is the applied course with more hands-on work. We tutor both."),
            ("When should we start tutoring?", "At the start of the semester, or before the Chemical Reactions unit, where naming and balancing equations first appear."),
        ],
        "related": [("SNC1W", "Grade 9 Science", None), ("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SBI3U", "Grade 11 Biology", "/sbi3u-biology-tutor-ottawa/"), ("SPH3U", "Grade 11 Physics", "/sph3u-physics-tutor-ottawa/"), ("MPM2D", "Grade 10 Math", "/mpm2d-math-tutor-ottawa/")],
    },
    {
        "slug": "mfm2p-grade-10-applied-math-tutor-ottawa",
        "guides": [("MPM2D vs MFM2P", "/mpm2d-vs-mfm2p/"), ("MCR3U vs MCF3M", "/mcr3u-vs-mcf3m/"), ("Online Math tutor", "/online-math-tutor-ontario/"), ("Exponent laws explained", "/exponent-laws-guide/"), ("Math tutor in Ottawa", "/math-tutor-ottawa/")],
        "code": "MFM2P", "short": "Grade 10 Applied Math",
        "crumb_name": "Math", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 10 · Applied",
        "unit_label": "Strand",
        "title": "MFM2P Grade 10 Applied Math Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 10 Applied Math (MFM2P) tutoring in Ottawa and online. Linear relations, quadratics, measurement and trigonometry, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 10 Applied Math (MFM2P) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 MFM2P coaching for Grade 10 Foundations of Mathematics (applied). We keep math practical and rebuild Grade 9 skills while covering every strand. Notes and stationery included.",
        "facts": [("Course", "Foundations of Mathematics, Grade 10, Applied"), ("Prerequisite", "MTH1W, Grade 9 Math"), ("Strands", "Measurement and trigonometry, linear relations, quadratic relations"), ("Leads to", "MBF3C (college) or MCF3M (university/college)"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Measurement & Trigonometry", "Similar triangles, the primary trig ratios, metric and imperial units, and surface area and volume of 3D shapes.", "ratios, proportions and rearranging formulas"),
            ("Modelling Linear Relations", "Graphing lines, slope and intercepts, writing equations of lines, and solving linear systems by graphing and by algebra.", "Grade 9 linear relations and solving equations"),
            ("Quadratic Relations", "Graphing parabolas, expanding and factoring simple quadratics, and solving real-world problems with quadratic relations.", "integers, the distributive property and exponents"),
        ],
        "plus": "Unit test and final exam prep, help with real-world word problems, and a smooth start to Grade 11 math.",
        "gap_line": "MFM2P is hands-on, but every strand still uses algebra. Most struggles trace back to Grade 9 skills like integers, fractions or solving equations, so we check those in the free assessment and fix them as we go.",
        "faq": [
            ("What is the difference between MFM2P and MPM2D?", "MFM2P is the applied Grade 10 course, with more real-world, hands-on problems. MPM2D is the academic course and leads to MCR3U. We tutor both and can help you think through the choice."),
            ("What can students take after MFM2P?", "MFM2P usually leads to MBF3C (Foundations for College Mathematics) or MCF3M (Functions and Applications). MCF3M can lead to Grade 12 courses such as MDM4U. Check pathways with your guidance counsellor."),
            ("Can a student move from MFM2P to MCR3U later?", "MCR3U normally requires MPM2D. Schools decide on options such as a transfer course, so ask your guidance counsellor. We can help strengthen the skills a switch would need."),
            ("When should we start tutoring?", "At the start of the semester, or before the quadratic relations strand, where expanding and factoring first appear."),
        ],
        "related": [("MTH1W", "Grade 9 Math", "/mth1w-grade-9-math-tutor-ottawa/"), ("MPM2D", "Grade 10 Math", "/mpm2d-math-tutor-ottawa/"), ("MBF3C", "Grade 11 College Math", None), ("MCF3M", "Functions & Applications", None), ("SNC2D", "Grade 10 Science", "/snc2d-grade-10-science-tutor-ottawa/")],
    },
    {
        "slug": "mdm4u-data-management-tutor-ottawa",
        "guides": [("MCR3U vs MCF3M", "/mcr3u-vs-mcf3m/"), ("How the top 6 average works", "/top-6-average-ontario-university/"), ("Grade 12 courses for university", "/grade-12-courses-for-university-ontario/"), ("Online Math tutor", "/online-math-tutor-ontario/")],
        "code": "MDM4U", "short": "Data Management",
        "crumb_name": "Math", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 12 · University",
        "unit_label": "Strand",
        "title": "MDM4U Data Management Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 12 Mathematics of Data Management (MDM4U) tutoring in Ottawa and online. Counting and probability, probability distributions, statistics and the culminating investigation, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Data Management (MDM4U) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 MDM4U coaching for Grade 12 Mathematics of Data Management. We make probability and statistics clear and guide students through the culminating investigation. Notes and stationery included.",
        "facts": [("Course", "Mathematics of Data Management, Grade 12, University Preparation"), ("Prerequisite", "MCR3U, Functions, or MCF3M, Functions and Applications"), ("Strands", "Counting and probability, probability distributions, organizing and analysing data, culminating investigation"), ("Needed for", "Accepted or recommended by many business, health, social science and life science programs"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Counting & Probability", "The fundamental counting principle, permutations, combinations and the probability of combined events.", "fractions, factorials and organized listing"),
            ("Probability Distributions", "Discrete distributions such as the binomial and hypergeometric, expected value, and the normal distribution.", "fractions, percentages and reading graphs"),
            ("Organization of Data for Analysis", "Types of data, sampling methods and bias, and organizing data in tables and graphs.", "building and reading graphs"),
            ("Statistical Analysis", "Measures of centre and spread, z-scores, correlation and regression, and judging claims made with statistics.", "substituting into formulas and linear relations"),
            ("Culminating Data Management Investigation", "Posing a question, collecting and analysing data, and presenting and critiquing the findings.", "report writing and spreadsheet skills"),
        ],
        "plus": "Unit test and final exam prep, step-by-step guidance on the culminating investigation (the work stays the student's own), and calculator and spreadsheet skills.",
        "gap_line": "MDM4U uses less algebra than MHF4U, but probability questions trip up students who rush. Most struggles come from fractions, percentages or reading a question carefully, so we check those in the free assessment and fix them as we go.",
        "faq": [
            ("Is MDM4U easier than MHF4U or MCV4U?", "Many students find it less abstract, with less algebra, but probability needs careful reasoning and the culminating investigation takes steady work. It suits students who like real-world data."),
            ("Do universities accept MDM4U?", "Many Ontario business, health science, social science and life science programs accept or recommend MDM4U, and some require it. Engineering and math programs usually require MCV4U instead. Check each program's admission requirements."),
            ("Can you help with the culminating investigation?", "Yes. We help students choose a workable question, plan their data collection and use statistics correctly. The investigation stays the student's own work."),
            ("Can you help with online or summer school MDM4U?", "Yes. We follow the same Ontario curriculum whether your child takes MDM4U in day school, summer school or online."),
        ],
        "related": [("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("MCF3M", "Functions & Applications", None), ("SBI4U", "Grade 12 Biology", "/sbi4u-biology-tutor-ottawa/")],
    },
    {
        "slug": "snc1w-grade-9-science-tutor-ottawa",
        "guides": [("Preparing for EQAO Grade 9 Math", "/how-to-prepare-for-eqao-grade-9-math/"), ("How to balance chemical equations", "/how-to-balance-chemical-equations/"), ("How to choose a tutor", "/how-to-choose-a-tutor/")],
        "code": "SNC1W", "short": "Grade 9 Science",
        "crumb_name": "Science", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 9 · De-streamed",
        "unit_label": "Strand",
        "title": "SNC1W Grade 9 Science Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 9 Science (SNC1W) tutoring in Ottawa and online. Ecosystems and climate change, the nature of matter, electricity and space exploration, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 9 Science (SNC1W) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 SNC1W coaching for the first year of high school science. We help students move from learning facts to explaining evidence, and build the study habits later sciences need. Notes and stationery included.",
        "facts": [("Course", "Science, Grade 9, De-streamed"), ("Prerequisite", "None; taken after Grade 8"), ("Strands", "Biology, chemistry, physics, and earth and space science, with STEM skills throughout"), ("Leads to", "SNC2D (academic) or SNC2P (applied) in Grade 10"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("STEM Skills, Careers & Connections", "Planning investigations, the engineering design process, coding to model ideas, and how science is used at work.", "fair tests, variables and recording data"),
            ("Biology: Sustainable Ecosystems & Climate Change", "How matter cycles and energy flows through ecosystems, and how climate change affects their balance.", "food webs, photosynthesis and reading graphs"),
            ("Chemistry: The Nature of Matter", "Atoms, elements and compounds, physical and chemical properties, and patterns in the periodic table.", "the particle theory and states of matter"),
            ("Physics: Principles & Applications of Electricity", "Static and current electricity, circuits, and how we produce and use electrical energy.", "simple formulas, division and units"),
            ("Earth & Space Science: Space Exploration", "The solar system, the universe, the Sun's effect on Earth, and the technology of space exploration.", "very large numbers and scientific notation"),
        ],
        "plus": "Unit test and final exam prep, a first proper lab report, and learning how to study for a high school science test.",
        "gap_line": "Grade 9 is often the first time a science test asks \"explain why\" and expects more than one sentence. When marks slip, the cause is usually reading, note-taking or basic math with formulas, not the science itself, so we check all three in the free assessment.",
        "faq": [
            ("Is SNC1W the same for every student?", "Yes. Since September 2022, Ontario has had one de-streamed Grade 9 Science course, SNC1W, in place of the separate academic and applied courses. Students choose between SNC2D and SNC2P in Grade 10."),
            ("Does SNC1W have a final exam?", "Under Ontario's policy from September 2026, Grade 9 science courses have a written exam worth 20% of the final mark. Your teen's course outline gives the date and format."),
            ("Which part of Grade 9 Science is hardest?", "Many students find electricity the most difficult, because current, voltage and resistance cannot be seen and come with formulas. Atoms and the periodic table are the most important for later chemistry."),
            ("Is it worth getting a tutor for Grade 9 Science?", "It depends on the student. It helps most when marks have dropped since Grade 8, when tests do not reflect what your teen knows, or when a science pathway is planned. The free assessment will tell you if help is needed."),
        ],
        "related": [("SNC2D", "Grade 10 Science", "/snc2d-grade-10-science-tutor-ottawa/"), ("MTH1W", "Grade 9 Math", "/mth1w-grade-9-math-tutor-ottawa/"), ("SBI3U", "Grade 11 Biology", "/sbi3u-biology-tutor-ottawa/"), ("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SPH3U", "Grade 11 Physics", "/sph3u-physics-tutor-ottawa/")],
    },
    {
        "slug": "sbi3c-college-biology-tutor-ottawa",
        "guides": [("Biology tutor in Ottawa", "/biology-tutor-ottawa/"), ("Online Biology tutor", "/online-biology-tutor-ontario/"), ("How to choose a tutor", "/how-to-choose-a-tutor/"), ("How to prepare for January exams", "/how-to-prepare-for-january-exams/")],
        "code": "SBI3C", "short": "Grade 11 College Biology",
        "crumb_name": "Biology", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 11 · College",
        "title": "SBI3C College Biology Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 11 College Biology (SBI3C) tutoring in Ottawa and online. Cellular biology, microbiology, genetics, anatomy of mammals and plants, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 11 College Biology (SBI3C) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 SBI3C coaching for students heading toward college programs in health, animal care, food or the environment. We connect every topic to real life and make the vocabulary stick. Notes and stationery included.",
        "facts": [("Course", "Biology, Grade 11, College Preparation"), ("Prerequisite", "SNC2D or SNC2P, Grade 10 Science"), ("Units", "5 strands, from cells to plants"), ("Useful for", "Many college health, animal care, food and environmental programs"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Cellular Biology", "Cell parts and their jobs, the molecules of life, and how substances move in and out of cells.", "Grade 10 cells and using a microscope"),
            ("Microbiology", "Bacteria, viruses, fungi and protists: which ones harm us, which ones help us, and how infections are controlled.", "cell structure and classifying living things"),
            ("Genetics", "Cell division, how traits are inherited, Punnett squares and genetic technologies.", "fractions, percentages and probability"),
            ("Anatomy of Mammals", "The digestive, respiratory and circulatory systems, how they work together, and the effect of lifestyle choices.", "Grade 10 tissues, organs and systems"),
            ("Plants in the Natural Environment", "Plant structure, growth and reproduction, and the roles plants play in ecosystems.", "photosynthesis and food webs"),
        ],
        "plus": "Unit test and final exam prep, practical lab and dissection write-ups, and help linking course topics to college programs.",
        "gap_line": "SBI3C has less theory than SBI3U, but nearly as many new words. Most lost marks come from mixing up similar terms or giving one-line answers, so we check Grade 10 basics in the free assessment, then practise saying and writing full explanations.",
        "faq": [
            ("Can SBI3C lead to SBI4U?", "Not in the usual pathway. SBI4U requires SBI3U. If your teen may want a university program that needs Grade 12 Biology, talk to the guidance counsellor about SBI3U before choosing."),
            ("Is there a Grade 12 college biology course after SBI3C?", "Ontario does not have a Grade 12 version of SBI3C. Students often continue with another college-level science such as SCH4C, which needs Grade 10 Science. Ask the school which Grade 12 options it offers."),
            ("Do college nursing or health programs accept SBI3C?", "Many Ontario college health programs accept Grade 11 or 12 college or university biology, but rules differ by program, and degree programs usually ask for U courses. Check each college's admission page."),
            ("Can you help with online or summer school SBI3C?", "Yes. We follow the Ontario SBI3C curriculum wherever the course is taken. The credit comes from the student's school."),
        ],
        "related": [("SBI3U", "Grade 11 Biology", "/sbi3u-biology-tutor-ottawa/"), ("SCH4C", "College Chemistry", "/sch4c-college-chemistry-tutor-ottawa/"), ("SNC2D", "Grade 10 Science", "/snc2d-grade-10-science-tutor-ottawa/"), ("MFM2P", "Grade 10 Applied Math", "/mfm2p-grade-10-applied-math-tutor-ottawa/"), ("SBI4U", "Grade 12 Biology", "/sbi4u-biology-tutor-ottawa/")],
    },
    {
        "slug": "mbf3c-college-math-tutor-ottawa",
        "guides": [("MCR3U vs MCF3M", "/mcr3u-vs-mcf3m/"), ("MPM2D vs MFM2P", "/mpm2d-vs-mfm2p/"), ("Online Math tutor", "/online-math-tutor-ontario/"), ("Math tutor in Ottawa", "/math-tutor-ottawa/")],
        "code": "MBF3C", "short": "Grade 11 College Math",
        "crumb_name": "Math", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 11 · College",
        "unit_label": "Strand",
        "title": "MBF3C Grade 11 College Math Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 11 Foundations for College Mathematics (MBF3C) tutoring in Ottawa and online. Quadratic and exponential models, personal finance, geometry and trigonometry, and data, with personalized notes and stationery included. Book a free assessment.",
        "h1": "Grade 11 College Math (MBF3C) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 MBF3C coaching for Grade 11 Foundations for College Mathematics. We make the math practical, from car loans to trigonometry on a job site, and rebuild Grade 9 and 10 skills along the way. Notes and stationery included.",
        "facts": [("Course", "Foundations for College Mathematics, Grade 11, College Preparation"), ("Prerequisite", "MFM2P, Grade 10 Applied Math"), ("Strands", "Mathematical models, personal finance, geometry and trigonometry, data management"), ("Leads to", "MAP4C, Grade 12 College Math"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Mathematical Models", "Quadratic relations in real situations, exponent rules, and exponential growth and decay with tables and graphs.", "expanding, factoring and Grade 10 parabolas"),
            ("Personal Finance", "Simple and compound interest, comparing savings and investment options, and the real costs of buying and running a vehicle.", "percentages and substituting into formulas"),
            ("Geometry & Trigonometry", "Nets, plans and scale models of 3D objects, the primary trig ratios, and the sine and cosine laws in acute triangles.", "ratios, rearranging formulas and Grade 10 right-triangle trig"),
            ("Data Management", "Collecting and analysing one-variable data, measures of centre and spread, and probability in everyday situations.", "fractions, percentages and reading graphs"),
        ],
        "plus": "Unit test and final exam prep, word-problem strategies, calculator and spreadsheet skills, and links between each topic and college programs or trades.",
        "gap_line": "MBF3C is practical, but money and measurement questions still need careful arithmetic and a bit of algebra. Most lost marks come from percentages, rearranging a formula or reading a long question, so we check those first and fix them as we go.",
        "faq": [
            ("What is MBF3C used for?", "MBF3C is a college preparation course. It leads to MAP4C in Grade 12, which many college programs and apprenticeships accept or require. Check the math requirement of each program your teen is considering."),
            ("Can a student go from MBF3C to university math?", "Not directly. MBF3C leads to MAP4C, not to MHF4U or MDM4U. A student who may want university math should talk to the guidance counsellor about MCF3M or MCR3U instead."),
            ("Is MBF3C easier than MCF3M?", "It has less algebra and more everyday applications such as interest and measurement, so many students find it more comfortable. Both courses still need solid Grade 9 and 10 skills."),
            ("Can you help with MBF3C online or in summer school?", "Yes. We follow the Ontario MBF3C curriculum wherever the course is taken. The credit comes from the student's school."),
        ],
        "related": [("MFM2P", "Grade 10 Applied Math", "/mfm2p-grade-10-applied-math-tutor-ottawa/"), ("MAP4C", "Grade 12 College Math", "/map4c-college-math-tutor-ottawa/"), ("MCF3M", "Functions & Applications", None), ("SCH4C", "College Chemistry", "/sch4c-college-chemistry-tutor-ottawa/"), ("SBI3C", "College Biology", "/sbi3c-college-biology-tutor-ottawa/")],
    },
    {
        "slug": "map4c-college-math-tutor-ottawa",
        "guides": [("MCR3U vs MCF3M", "/mcr3u-vs-mcf3m/"), ("How to prepare for January exams", "/how-to-prepare-for-january-exams/"), ("Online Math tutor", "/online-math-tutor-ontario/")],
        "code": "MAP4C", "short": "Grade 12 College Math",
        "crumb_name": "Math", "crumb_href": "/courses/", "nav": "Courses", "badge": "Grade 12 · College",
        "unit_label": "Strand",
        "title": "MAP4C Grade 12 College Math Tutor in Ottawa & Online | QueensCoaching",
        "desc": "1-on-1 Grade 12 Foundations for College Mathematics (MAP4C) tutoring in Ottawa and online. Exponential models and formulas, annuities, mortgages and budgets, measurement and trigonometry, and two-variable data. Notes and stationery included. Book a free assessment.",
        "h1": "Grade 12 College Math (MAP4C) Tutor in Ottawa & Online",
        "intro": "Personalized 1-on-1 MAP4C coaching for Grade 12 Foundations for College Mathematics, the last high school math course for many college and apprenticeship pathways. We connect each strand to real decisions and make sure the basics are solid before college. Notes and stationery included.",
        "facts": [("Course", "Foundations for College Mathematics, Grade 12, College Preparation"), ("Prerequisite", "MBF3C or MCF3M"), ("Strands", "Mathematical models, personal finance, geometry and trigonometry, data management"), ("Useful for", "Many college business, health, technology and trades programs"), ("Format", "1-on-1, in person in Ottawa or online")],
        "units": [
            ("Mathematical Models", "Solving exponential equations, rearranging formulas used at work, and choosing linear, quadratic or exponential models for real data.", "exponent laws and solving equations"),
            ("Personal Finance", "Annuities, mortgages and loans, comparing renting and owning, and building a realistic budget.", "compound interest and percentages from Grade 11"),
            ("Geometry & Trigonometry", "Measurement in metric and imperial units, area and volume of composite shapes, and trigonometry in acute triangles.", "unit conversions and the sine and cosine laws"),
            ("Data Management", "Two-variable data, scatter plots and lines of best fit, and judging claims made with statistics in the media.", "graphing and the equation of a line"),
        ],
        "plus": "Unit test and final exam prep, spreadsheet and financial calculator skills, and help checking the math requirement for college applications.",
        "gap_line": "MAP4C pulls together years of practical math. Students who struggle usually have one older gap, such as exponent rules, unit conversions or rearranging formulas, so we find it in the free assessment and fix it while we cover the course.",
        "faq": [
            ("Which college programs need MAP4C?", "Many college business, health, technology and trades programs ask for a Grade 12 college or university math credit, and MAP4C often meets it. Some technology programs prefer MCT4C. Check each program's admission page."),
            ("Can MAP4C be taken after MCF3M?", "Yes. The prerequisite is MBF3C or MCF3M, so students from either Grade 11 course can take it."),
            ("Does MAP4C count for university?", "MAP4C is a college preparation course, so most university programs do not accept it as a Grade 12 U or M course. Students considering university should look at MDM4U, MHF4U or MCV4U."),
            ("Can you help with MAP4C online or in summer school?", "Yes. We follow the Ontario MAP4C curriculum wherever the course is taken. The credit comes from the student's school."),
        ],
        "related": [("MBF3C", "Grade 11 College Math", "/mbf3c-college-math-tutor-ottawa/"), ("MCF3M", "Functions & Applications", None), ("MDM4U", "Data Management", "/mdm4u-data-management-tutor-ottawa/"), ("SCH4C", "College Chemistry", "/sch4c-college-chemistry-tutor-ottawa/"), ("MFM2P", "Grade 10 Applied Math", "/mfm2p-grade-10-applied-math-tutor-ottawa/")],
    },
]

e = html.escape

GA_ID = "G-Z6NWKE0DK0"
GTAG = (
    '<!-- Google tag (gtag.js) -->\n'
    f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n'
    '<script>\n'
    '  window.dataLayer = window.dataLayer || [];\n'
    '  function gtag(){dataLayer.push(arguments);}\n'
    "  gtag('js', new Date());\n"
    f"  gtag('config', '{GA_ID}');\n"
    "  // Lead tracking: booking form, WhatsApp, phone and email clicks\n"
    "  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href'),n=null;if(h.indexOf('docs.google.com/forms')>-1)n='generate_lead';else if(h.indexOf('wa.me/')>-1)n='whatsapp_click';else if(h.indexOf('g.page/r/')>-1)n='review_click';else if(h.indexOf('tel:')===0)n='phone_click';else if(h.indexOf('mailto:')===0)n='email_click';if(n)gtag('event',n,{link_url:h,link_text:(a.textContent||'').trim().slice(0,80),page_path:location.pathname});});\n"
    '</script>'
)
HEAD_FONTS = GTAG + '\n' + '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=DM+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">'

LOGO = '<svg width="48" height="48" viewBox="0 0 80 80" aria-hidden="true"><path d="M12 30 L17 10 L28 22 L40 4 L52 22 L63 10 L68 30 Z" fill="#D4A73C"/><path d="M6 36 Q22 30 39 37 V74 Q22 67 6 73 Z" fill="#4B2A7B"/><path d="M74 36 Q58 30 41 37 V74 Q58 67 74 73 Z" fill="#6B45A3"/></svg>'

WA_ICON = '<svg width="30" height="30" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.4-.2z"/></svg>'

# ---------- Shared site menu (used by every generated page) ----------
# To add a page to the menu, add it to the matching list below and re-run all generators.
NAV_COURSES = [
    ("Math", [("Grade 9 Math", "MTH1W", "/mth1w-grade-9-math-tutor-ottawa/"), ("Grade 10 Math", "MPM2D", "/mpm2d-math-tutor-ottawa/"), ("Grade 10 Applied Math", "MFM2P", "/mfm2p-grade-10-applied-math-tutor-ottawa/"),
              ("Grade 11 Functions", "MCR3U", "/mcr3u-functions-tutor-ottawa/"), ("Advanced Functions", "MHF4U", "/mhf4u-advanced-functions-tutor-ottawa/"),
              ("Calculus & Vectors", "MCV4U", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("Data Management", "MDM4U", "/mdm4u-data-management-tutor-ottawa/"),
              ("Grade 11 College Math", "MBF3C", "/mbf3c-college-math-tutor-ottawa/"), ("Grade 12 College Math", "MAP4C", "/map4c-college-math-tutor-ottawa/")]),
    ("Chemistry", [("Grade 11 Chemistry", "SCH3U", "/sch3u-chemistry-tutor-ottawa/"), ("Grade 12 Chemistry", "SCH4U", "/sch4u-chemistry-tutor-ottawa/"),
                   ("Grade 12 College Chemistry", "SCH4C", "/sch4c-college-chemistry-tutor-ottawa/")]),
    ("Biology", [("Grade 11 Biology", "SBI3U", "/sbi3u-biology-tutor-ottawa/"), ("Grade 12 Biology", "SBI4U", "/sbi4u-biology-tutor-ottawa/"), ("Grade 11 College Biology", "SBI3C", "/sbi3c-college-biology-tutor-ottawa/")]),
    ("Physics", [("Grade 11 Physics", "SPH3U", "/sph3u-physics-tutor-ottawa/"), ("Grade 12 Physics", "SPH4U", "/sph4u-physics-tutor-ottawa/")]),
    ("Science", [("Grade 9 Science", "SNC1W", "/snc1w-grade-9-science-tutor-ottawa/"), ("Grade 10 Science", "SNC2D", "/snc2d-grade-10-science-tutor-ottawa/")]),
]
NAV_AREAS = [("Kanata", "/tutor-kanata-ottawa/"), ("Barrhaven", "/tutor-barrhaven-ottawa/"), ("Orléans", "/tutor-orleans-ottawa/"),
             ("Nepean", "/tutor-nepean-ottawa/"), ("Stittsville", "/tutor-stittsville-ottawa/"), ("Findlay Creek", "/tutor-findlay-creek-ottawa/"),
             ("Riverside South", "/tutor-riverside-south-ottawa/"), ("Online, anywhere", "/online-tutoring-ontario/")]
NAV_GUIDES = [("How to prepare for January exams", "/how-to-prepare-for-january-exams/"), ("Preparing for EQAO Grade 9 Math", "/how-to-prepare-for-eqao-grade-9-math/"),
              ("How the top 6 average works", "/top-6-average-ontario-university/"), ("MCR3U vs MCF3M", "/mcr3u-vs-mcf3m/"),
              ("MPM2D vs MFM2P", "/mpm2d-vs-mfm2p/")]

TOPBAR = (
    '<div class="topbar"><div class="wrap">\n'
    '  <span>Grade 9–12 Math &amp; Science · Free assessment · In person in Ottawa · Online worldwide</span>\n'
    '  <a href="tel:+16132976844">Call or WhatsApp +1 613.297.6844</a>\n'
    '</div></div>'
)

NAV_JS = """<script>
(function(){var h=document.querySelector('.site-header');if(!h)return;var b=h.querySelector('.burger');
function closeAll(){h.querySelectorAll('.dd.open').forEach(function(x){x.classList.remove('open');x.querySelector('.dd-toggle').setAttribute('aria-expanded','false');});}
b.addEventListener('click',function(){var o=h.classList.toggle('menu-open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');});
h.querySelectorAll('.dd-toggle').forEach(function(t){t.addEventListener('click',function(){var d=t.parentNode,o=!d.classList.contains('open');closeAll();if(o){d.classList.add('open');t.setAttribute('aria-expanded','true');}});});
document.addEventListener('click',function(ev){if(!h.contains(ev.target))closeAll();});
document.addEventListener('keydown',function(ev){if(ev.key==='Escape'){h.classList.remove('menu-open');closeAll();}});})();
</script>"""


def header(active=""):
    """Site header with the tab menu. active = Courses | Exam Prep | How It Works | Areas | Guides | About | Book"""
    def cur(k):
        return ' aria-current="page"' if active == k else ''

    def dd(key, label, href, panel, wide=False):
        return (f'<div class="dd"><a class="top" href="{href}"{cur(key)}>{label}</a>'
                f'<button class="dd-toggle" type="button" aria-expanded="false" aria-label="Show {label} menu">▾</button>'
                f'<div class="dd-panel{" dd-wide" if wide else ""}">{panel}</div></div>')
    cols = "".join(
        f'<div><p class="dd-h">{e(g)}</p>' + "".join(f'<a href="{h}">{e(t)}<small>{e(code)}</small></a>' for t, code, h in items) + '</div>'
        for g, items in NAV_COURSES)
    courses = cols + '<a class="dd-all" href="/courses/">See all courses →</a>'
    areas = "".join(f'<a href="{h}">{e(t)}</a>' for t, h in NAV_AREAS) + '<a class="dd-all" href="/areas/">All areas →</a>'
    guides = "".join(f'<a href="{h}">{e(t)}</a>' for t, h in NAV_GUIDES) + '<a class="dd-all" href="/guides/">All parent guides →</a>'
    return f'''<header class="site-header"><div class="wrap">
  <a class="logo" href="/" aria-label="QueensCoaching home">{LOGO}<span><span class="logo-name">QueensCoaching</span><span class="logo-tag">Rule your subject</span></span></a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span></span><span></span><span></span></button>
  <nav class="nav" id="site-nav" aria-label="Main">
    {dd("Courses", "Courses", "/courses/", courses, True)}
    <a class="top" href="/exam-prep/"{cur("Exam Prep")}>Exam Prep</a>
    <a class="top" href="/how-it-works/"{cur("How It Works")}>How It Works</a>
    {dd("Areas", "Areas", "/areas/", areas)}
    {dd("Guides", "Parent Guides", "/guides/", guides)}
    <a class="top" href="/about-harleen-kaur/"{cur("About")}>About</a>
    <a class="btn btn-gold nav-btn" href="/book/"{cur("Book")}>Book Free Assessment</a>
  </nav>
</div></header>
{NAV_JS}'''


def ld(*objs):
    return "\n".join(f'<script type="application/ld+json">\n{json.dumps(x, ensure_ascii=False, indent=2)}\n</script>' for x in objs)


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": SITE + h} for i, (n, h) in enumerate(items, 1)]}


def breadcrumb(items):
    """items: [(name, href or None)] -> visible breadcrumb row (inside a .brand section)."""
    parts = [f'<a href="{h}">{e(n)}</a>' if h else f'<span>{e(n)}</span>' for n, h in items]
    return f'<div class="wrap"><nav class="breadcrumb" aria-label="Breadcrumb">{" › ".join(parts)}</nav></div>'


def cta_band(h="Strong basics today. University-ready tomorrow.", p="Start with a free assessment and foundations check. No obligation."):
    return f'''<section class="section brand cta"><div class="wrap narrow">
  <h2>{h}</h2>
  <p>{p}</p>
  <div class="btn-row" style="justify-content:center">
    <a class="btn btn-gold" href="/book/">Book Free Assessment</a>
    <a class="btn btn-outline" href="https://wa.me/16132976844">Chat on WhatsApp</a>
  </div>
</div></section>'''


FOOTER = '''<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-col">
      <strong style="font-family:var(--serif);font-size:24px">QueensCoaching</strong>
      <span>Grade 9–12 Math &amp; Science coaching. In person in Ottawa, online worldwide.</span>
      <span><a class="hl" href="/about-harleen-kaur/">Harleen Kaur</a>, Founder &amp; Lead Coach</span>
      <a class="hl" href="mailto:myqueenscoaching@gmail.com">myqueenscoaching@gmail.com</a>
      <a class="hl" href="tel:+16132976844">+1 613.297.6844</a>
    </div>
    <div class="footer-col"><strong>Courses</strong><a href="/math-tutor-ottawa/">Math tutor in Ottawa</a><a href="/chemistry-tutor-ottawa/">Chemistry tutor in Ottawa</a><a href="/physics-tutor-ottawa/">Physics tutor in Ottawa</a><a href="/sch4u-chemistry-tutor-ottawa/">SCH4U Chemistry</a><a href="/sbi4u-biology-tutor-ottawa/">SBI4U Biology</a><a href="/courses/">All courses</a></div>
    <div class="footer-col"><strong>Exam prep</strong><a href="/exam-prep/">January &amp; June exams</a><a href="/exam-prep/">EQAO Grade 9 Math</a><a href="/exam-prep/">SAT, ACT &amp; AP</a><a href="/exam-prep/">IB, GCSE &amp; A-levels</a><a href="/guides/">Parent guides</a></div>
    <div class="footer-col"><strong>Areas</strong><a href="/tutor-orleans-ottawa/">Tutor in Orléans</a><a href="/tutor-kanata-ottawa/">Tutor in Kanata</a><a href="/tutor-barrhaven-ottawa/">Tutor in Barrhaven</a><a href="/tutor-nepean-ottawa/">Tutor in Nepean</a><a href="/tutor-stittsville-ottawa/">Tutor in Stittsville</a><a href="/online-tutoring-ontario/">Online across Ontario</a><a href="/areas/">All areas</a></div>
    <div class="footer-col"><strong>Get started</strong><a href="/book/">Book a free assessment</a><a href="https://wa.me/16132976844">WhatsApp us</a><a href="/how-it-works/">How it works</a><a href="/book/#faq">FAQ</a><a href="https://g.page/r/CS7iYiJB7OacEBM/review" target="_blank" rel="noopener">Leave a Google review</a></div>
  </div>
  <div class="wrap footer-legal">
    <p>Disclaimer: Results vary by learner. QueensCoaching is an independent tutoring service and is not affiliated with any school board, university or exam body, including EQAO, College Board, ACT, the International Baccalaureate Organization, Cambridge, CBSE, Qualifications Scotland or the University of Waterloo. Exam names are trademarks of their owners.</p>
    <p>Privacy: this site uses Google Analytics to count visits and see which pages help families most. We never sell your information.</p>
    <p>© 2027 QueensCoaching</p>
  </div>
</footer>'''


def shell(title, desc, path, body, lds="", active="", robots=""):
    """Full page wrapper for hub pages and guides: head, GA, menu, footer, WhatsApp button."""
    url = SITE + path
    return f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">{robots}
<meta name="theme-color" content="#4B2A7B">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="QueensCoaching">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta property="og:locale" content="en_CA">
<meta name="twitter:card" content="summary_large_image">
{HEAD_FONTS}
<link rel="stylesheet" href="/styles.css">
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{TOPBAR}
{header(active)}

<main id="main">
{body}
</main>

{FOOTER}

<a class="wa-float" href="https://wa.me/16132976844" aria-label="Chat with QueensCoaching on WhatsApp">{WA_ICON}</a>
</body>
</html>
'''


def page(c):
    url = f"{SITE}/{c['slug']}/"
    course_ld = {
        "@context": "https://schema.org", "@type": "Course",
        "name": f"{c['code']} {c['short']} Tutoring",
        "courseCode": c["code"], "description": c["desc"],
        "provider": {"@type": "EducationalOrganization", "@id": f"{SITE}/#business", "name": "QueensCoaching", "url": SITE + "/"},
        "hasCourseInstance": [
            {"@type": "CourseInstance", "courseMode": "Onsite", "location": "Ottawa, ON"},
            {"@type": "CourseInstance", "courseMode": "Online"},
        ],
    }
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]}
    crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": c.get("crumb_name", "Chemistry"), "item": SITE + c.get("crumb_href", "/chemistry-tutor-ottawa/")},
        {"@type": "ListItem", "position": 3, "name": f"{c['code']} {c['short']}", "item": url}]}
    lds = "\n".join(f'<script type="application/ld+json">\n{json.dumps(x, ensure_ascii=False, indent=2)}\n</script>' for x in (course_ld, faq_ld, crumb_ld))

    facts = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in c["facts"])
    units = "".join(
        f'<article class="unit"><p class="num">{c.get("unit_label", "Unit")} {i}</p><h3>{e(t)}</h3><p>{e(d)}</p><p class="rebuild"><strong>Basics we rebuild:</strong> {e(b)}</p></article>'
        for i, (t, d, b) in enumerate(c["units"], 1))
    units += f'<article class="unit card-feature"><p class="num">Plus</p><h3>Exams &amp; lab reports</h3><p>{e(c["plus"])}</p></article>'
    faqs = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in c["faq"])
    slugs = {x["code"]: f'/{x["slug"]}/' for x in COURSES}
    related = "".join(
        (f'<a class="pill" href="{h or slugs[code]}"><strong>{e(code)}</strong> {e(n)}</a>' if (h or code in slugs) else f'<span class="pill"><strong>{e(code)}</strong> {e(n)}</span>')
        for code, n, h in c["related"])
    guides = ""
    if c.get("guides"):
        guides = '<h2 style="margin:28px 0 16px;font-size:20px">Parent guides</h2><div class="pills">' + "".join(
            f'<a class="pill" href="{h}">{e(t)} →</a>' for t, h in c["guides"]) + '</div>'


    return f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c['title'])}</title>
<meta name="description" content="{e(c['desc'])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#4B2A7B">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="QueensCoaching">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta property="og:locale" content="en_CA">
<meta name="twitter:card" content="summary_large_image">
{HEAD_FONTS}
<link rel="stylesheet" href="/styles.css">
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{TOPBAR}
{header('Courses')}

<main id="main">
<section class="brand">
  <div class="wrap"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="{c.get('crumb_href', '/chemistry-tutor-ottawa/')}">{e(c.get('crumb_name', 'Chemistry'))}</a> › <span>{e(c['code'])} {e(c['short'])}</span></nav></div>
  <div class="wrap hero" style="display:grid;gap:48px;grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr));align-items:center;padding-top:40px;padding-bottom:72px">
    <div class="hero-copy">
      <span class="badge badge-solid">{e(c.get('badge', 'Signature program'))}</span>
      <h1 style="margin:0;font-family:var(--serif);font-weight:600;font-size:clamp(34px,4.4vw,54px);letter-spacing:-.02em;line-height:1.08">{e(c['h1'])}</h1>
      <p class="hero-sub">{e(c['intro'])}</p>
      <div class="btn-row">
        <a class="btn btn-gold" href="/book/">Book a Free {e(c['code'])} Assessment</a>
        <a class="btn btn-outline" href="https://wa.me/16132976844">WhatsApp us</a>
      </div>
    </div>
    <div class="white-card">
      <h2 style="margin:0;font-family:var(--serif);font-size:24px;font-weight:600;color:var(--purple)">{e(c['code'])} at a glance</h2>
      <dl class="facts">{facts}</dl>
    </div>
  </div>
</section>

<section class="section"><div class="wrap">
  <p class="eyebrow">What we cover</p>
  <h2 class="h2">Every {e(c['code'])} unit, and the basics behind it</h2>
  <p class="lead">For each unit we cover the course material and the earlier skill students most often need to rebuild.</p>
  <div class="grid-wide">{units}</div>
</div></section>

<section class="section alt"><div class="wrap grid-2">
  <div>
    <p class="eyebrow">Included with {e(c['code'])} coaching</p>
    <h2 class="h2">We fix the basics while we cover the curriculum.</h2>
    <p style="margin:0 0 12px;font-size:18px;color:var(--ink-soft)">Looking for an <strong>{e(c['code'])} tutor in Ottawa</strong> or online? Our <strong>high school {e(c['crumb_name'] if c.get('crumb_name') else 'Chemistry').lower()} tutors</strong> teach {e(c['code'])} 1-on-1, in person or live online.</p>
    <p style="margin:0;font-size:18px;color:var(--ink-soft)">{e(c['gap_line'])}</p>
  </div>
  <ul class="check-list">
    <li><strong>Personalized notes</strong> for every unit, kept in a binder</li>
    <li><strong>All stationery included</strong>: notebooks, binders, worksheets</li>
    <li><strong>True 1-on-1 attention</strong> every session</li>
    <li><strong>Practice tests</strong> before every unit test and the final exam</li>
    <li><strong>Monthly progress note</strong> for parents</li>
  </ul>
</div></section>

<section class="section"><div class="wrap narrow">
  <h2 class="h2" style="margin-bottom:28px">{e(c['code'])} questions</h2>
  <div class="faq">{faqs}</div>
</div></section>

<section style="padding-bottom:80px"><div class="wrap">
  <h2 style="margin:0 0 16px;font-size:20px">Related courses</h2>
  <div class="pills">{related}</div>
  {guides}
</div></section>

<section class="section brand cta"><div class="wrap narrow">
  <h2>Ready to master {e(c['code'])}?</h2>
  <p>Book a free assessment with a foundations check. No obligation.</p>
  <div class="btn-row" style="justify-content:center">
    <a class="btn btn-gold" href="/book/">Book Free Assessment</a>
    <a class="btn btn-outline" href="https://wa.me/16132976844">Chat on WhatsApp</a>
  </div>
</div></section>
</main>

{FOOTER}

<a class="wa-float" href="https://wa.me/16132976844" aria-label="Chat with QueensCoaching on WhatsApp">{WA_ICON}</a>
</body>
</html>
'''


if __name__ == "__main__":
    root = sys.argv[1]
    for c in COURSES:
        d = os.path.join(root, c["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(page(c))
        print("wrote", c["slug"])
