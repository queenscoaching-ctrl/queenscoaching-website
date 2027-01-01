"""Builds QueensCoaching parent guides and subject hub pages, plus the /guides/ index.
Usage: python3 -I tools/make_guides.py <site_folder>
To add a guide: add an entry to GUIDES (kind "guide" or "hub"), add it to NAV_GUIDES in
make_course_pages.py if it should appear in the menu, add it to sitemap.xml, and re-run.
Rules: accurate to the Ontario curriculum, no invented statistics, results, testimonials or prices.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_course_pages import SITE, COURSES, e, shell, ld, crumbs_ld, breadcrumb, cta_band  # noqa: E402

WA = "https://wa.me/16132976844"
PUBLISHED = "2026-11-13"

INLINE_CTA = ('<div class="inline-cta"><p>Not sure where the gaps are? A free assessment finds them, '
              'and you get a written plan within 24 hours.</p>'
              '<a class="btn btn-gold" href="/book/">Book Free Assessment</a></div>')

GUIDES = [
    {
        "slug": "is-sch3u-hard", "kind": "guide", "card": "Grade 11 Chemistry", "updated": "2026-12-04",
        "title": "Is SCH3U Hard? Grade 11 Chemistry Explained for Parents & Students | QueensCoaching",
        "desc": "Is SCH3U (Grade 11 Chemistry) hard? What makes it a step up, which units students find hardest, the warning signs, and how to do well. A plain-English guide for Ontario families.",
        "h1": "Is SCH3U hard? Grade 11 Chemistry explained",
        "sub": "A plain-English guide for Ontario parents and students: what makes SCH3U a step up, where students usually get stuck, and how to do well.",
        "answer": "SCH3U is a real step up from Grade 10 Science, mainly because it is the first course where chemistry becomes math-heavy. Most students find the Quantities in Chemical Reactions unit (the mole and stoichiometry) the hardest. With solid fractions, ratios and algebra, and steady practice, it is very manageable.",
        "sections": [
            ("What is SCH3U?", """<p>SCH3U is the Ontario Grade 11 Chemistry course, University Preparation. Its prerequisite is Grade 10 Science (SNC2D), and it leads to Grade 12 Chemistry (SCH4U). It has five content strands, plus scientific investigation skills that run through the whole course:</p>
<ul><li><strong>Matter, Chemical Trends and Chemical Bonding</strong>: atomic structure, the periodic table, ionic and covalent bonds</li>
<li><strong>Chemical Reactions</strong>: reaction types, writing and balancing equations</li>
<li><strong>Quantities in Chemical Reactions</strong>: the mole, molar mass, stoichiometry and percentage yield</li>
<li><strong>Solutions and Solubility</strong>: concentration, dilution, solubility, acids and bases</li>
<li><strong>Gases and Atmospheric Chemistry</strong>: the gas laws, the ideal gas law and air quality</li></ul>
<p>See the full <a href="/sch3u-chemistry-tutor-ottawa/">SCH3U course page</a> for how we coach each unit.</p>"""),
            ("Why do students find SCH3U hard?", """<p>SCH3U is not hard because students are "not science people". It is hard for four practical reasons:</p>
<ul><li><strong>A new language.</strong> Naming compounds and writing formulas feels like learning vocabulary in a new language, and everything after depends on it.</li>
<li><strong>Much more math.</strong> The mole, stoichiometry, concentration and the gas laws all use ratios, unit conversions, scientific notation and rearranging formulas.</li>
<li><strong>Each unit builds on the last.</strong> If balancing equations is shaky, stoichiometry falls apart. If stoichiometry is shaky, solutions and gases feel impossible.</li>
<li><strong>Lab reports.</strong> Many students have not written a full lab report with data, sources of error and conclusions before.</li></ul>"""),
            ("Which SCH3U units are hardest?", """<div class="table-wrap"><table class="compare"><thead><tr><th>Unit</th><th>What students find tricky</th><th>The basics behind it</th></tr></thead><tbody>
<tr><td>Bonding</td><td>Predicting bond type, drawing Lewis structures</td><td>Grade 10 atoms, ions and the periodic table</td></tr>
<tr><td>Chemical Reactions</td><td>Balancing equations, predicting products</td><td>Writing correct chemical formulas</td></tr>
<tr><td>Quantities (the mole)</td><td>Mole conversions, stoichiometry, limiting reagent</td><td>Fractions, ratios and unit conversions</td></tr>
<tr><td>Solutions</td><td>Concentration and dilution problems</td><td>Rearranging formulas</td></tr>
<tr><td>Gases</td><td>Choosing and using the right gas law</td><td>Algebra with several variables, units of temperature and pressure</td></tr>
</tbody></table></div>
<p>The mole unit is the turning point for most students. Getting help before or during it makes the rest of the course much smoother.</p>"""),
            ("Signs your teen needs help in SCH3U", """<ul><li>They understand it in class but blank on the test</li>
<li>Marks drop when the mole and stoichiometry unit starts</li>
<li>They can get an answer but cannot explain the steps</li>
<li>They spend hours on homework with little progress</li>
<li>Units and significant figures keep costing marks</li></ul>
<p>Each of these usually points to one or two specific gaps, often from Grade 9 or 10 math, rather than the whole course.</p>"""),
            ("How to do well in SCH3U", """<ul><li><strong>Master naming and formulas early.</strong> Short daily practice beats one long session.</li>
<li><strong>Learn one method for the mole</strong>, such as dimensional analysis, and use it every time.</li>
<li><strong>Write units on every number.</strong> Units catch most mistakes before the teacher does.</li>
<li><strong>Balance equations until it is automatic.</strong> Stoichiometry depends on it.</li>
<li><strong>Do practice tests</strong> before every unit test, under time, then review every mistake.</li></ul>
<p>Want a coach for this? See our <a href="/chemistry-tutor-ottawa/">private and online Chemistry tutoring in Ottawa</a>.</p>"""),
            ("What parents can do", """<p>You do not need to remember chemistry to help:</p>
<ul><li>Ask your teen to teach you one step. Explaining it shows what they really understand.</li>
<li>Look at the course outline together and mark when the mole unit starts.</li>
<li>Get help early, before marks drop, not after the first low test.</li>
<li>Book a free assessment to find the exact gaps. We check the Grade 9 and 10 skills SCH3U depends on.</li></ul>"""),
            ("Do you need SCH3U for university?", """<p>SCH3U is the prerequisite for SCH4U, and SCH4U is required by many Ontario health science, life science and engineering programs. Requirements differ by program and university, so always check each program's admission page. Our guide <a href="/sch3u-vs-sch4u/">SCH3U vs SCH4U</a> explains what changes in Grade 12.</p>"""),
        ],
        "faq": [
            ("Is SCH3U harder than SBI3U?", "Many students find SCH3U more math-heavy than Grade 11 Biology, which has more reading and memorizing. Which feels harder depends on your teen's strengths."),
            ("What is the hardest unit in SCH3U?", "For most students it is Quantities in Chemical Reactions, which covers the mole and stoichiometry. It relies on fractions, ratios and unit conversions."),
            ("Can you help with SCH3U taken online or in summer school?", "Yes. We follow the same Ontario curriculum whether SCH3U is taken in day school, summer school or online."),
            ("When should we start SCH3U tutoring?", "At the start of the course, or at the latest before the mole unit. Students who join mid-course can still catch up before the final exam."),
        ],
        "related": [("Chemistry", "Tutor in Ottawa", "/chemistry-tutor-ottawa/"), ("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SCH3U vs SCH4U", "Guide", "/sch3u-vs-sch4u/"), ("January exams", "Guide", "/how-to-prepare-for-january-exams/"), ("Balancing equations", "Guide", "/how-to-balance-chemical-equations/"), ("Stoichiometry", "Guide", "/how-to-do-stoichiometry/")],
    },
    {
        "slug": "sch3u-vs-sch4u", "kind": "guide", "card": "Grade 11 vs Grade 12 Chemistry",
        "title": "SCH3U vs SCH4U: What Changes in Grade 12 Chemistry | QueensCoaching",
        "desc": "SCH3U vs SCH4U compared: units, math level, prerequisites and who needs Grade 12 Chemistry. Which SCH3U skills matter most in SCH4U, and how to prepare. A guide for Ontario families.",
        "h1": "SCH3U vs SCH4U: what changes in Grade 12 Chemistry",
        "sub": "A side-by-side guide to Ontario Grade 11 and Grade 12 Chemistry, and the SCH3U skills that decide how SCH4U goes.",
        "answer": "SCH3U (Grade 11) builds the foundations: bonding, reactions, the mole, solutions and gases. SCH4U (Grade 12) applies them to university-level topics: organic chemistry, structure and properties, energy and rates, equilibrium and electrochemistry. SCH3U is the prerequisite for SCH4U, and most SCH4U struggles trace back to SCH3U skills.",
        "sections": [
            ("SCH3U and SCH4U side by side", """<div class="table-wrap"><table class="compare"><thead><tr><th></th><th>SCH3U · Grade 11</th><th>SCH4U · Grade 12</th></tr></thead><tbody>
<tr><td><strong>Course type</strong></td><td>University Preparation</td><td>University Preparation</td></tr>
<tr><td><strong>Prerequisite</strong></td><td>Grade 10 Science (SNC2D)</td><td>SCH3U</td></tr>
<tr><td><strong>Content strands</strong></td><td>Matter, chemical trends and bonding · Chemical reactions · Quantities in chemical reactions · Solutions and solubility · Gases and atmospheric chemistry</td><td>Organic chemistry · Structure and properties of matter · Energy changes and rates of reaction · Chemical systems and equilibrium · Electrochemistry</td></tr>
<tr><td><strong>Math</strong></td><td>Ratios, unit conversions, scientific notation, rearranging formulas</td><td>All of SCH3U, plus longer multi-step problems, equilibrium expressions and logarithms for pH</td></tr>
<tr><td><strong>Why it matters</strong></td><td>Prerequisite for SCH4U</td><td>Required by many health science, life science and engineering programs</td></tr>
</tbody></table></div>"""),
            ("Which SCH3U skills matter most in SCH4U?", """<ul><li><strong>Stoichiometry and the mole</strong> come back in energy changes, rates and equilibrium.</li>
<li><strong>Balancing equations</strong> becomes balancing redox reactions in electrochemistry.</li>
<li><strong>Bonding and molecular shape</strong> are the starting point for organic chemistry and structure and properties.</li>
<li><strong>Acids and bases</strong> from the solutions unit grow into pH and equilibrium calculations.</li></ul>
<p>If any of these felt shaky in Grade 11, it is worth fixing before SCH4U starts. See <a href="/is-sch3u-hard/">Is SCH3U hard?</a> for the most common gaps.</p>"""),
            ("Is SCH4U harder than SCH3U?", """<p>Most students find SCH4U harder, for two reasons: the topics are more abstract, and each calculation has more steps. But SCH4U is also more predictable. Students who start with strong SCH3U skills often find Grade 12 goes better than Grade 11 did, because the methods are familiar.</p>"""),
            ("Should you take SCH4U if SCH3U was a struggle?", """<p>If your teen's university program needs SCH4U, a hard SCH3U year is a reason to prepare, not a reason to drop it. The usual fix is to close the specific SCH3U gaps first (often the mole, stoichiometry or balancing equations) during the summer or the first weeks of the semester.</p>"""),
            ("What parents can do", """<ul><li>Check which university programs your teen is considering and whether they list SCH4U.</li>
<li>Look back at the SCH3U units with the lowest marks. Those are the gaps to close.</li>
<li>Start support at the beginning of SCH4U, not after the first test.</li>
<li>Book a free assessment. We check the SCH3U skills SCH4U depends on and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Can you take SCH4U without SCH3U?", "SCH3U is the official prerequisite for SCH4U. Schools decide on any exceptions, so ask your child's guidance counsellor."),
            ("Do I need SCH4U for university?", "Many Ontario health science, life science and engineering programs require it. Always check each program's admission requirements."),
            ("When should my teen start preparing for SCH4U?", "The summer before, or the first weeks of the semester. Reviewing stoichiometry and balancing equations first makes the biggest difference."),
            ("Do you teach both SCH3U and SCH4U?", "Yes. Both are part of our signature Chemistry program, 1-on-1 in Ottawa or online, with personalized notes and stationery included."),
        ],
        "related": [("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("Is SCH3U hard?", "Guide", "/is-sch3u-hard/"), ("Chemistry", "Tutor in Ottawa", "/chemistry-tutor-ottawa/"), ("Balancing equations", "Guide", "/how-to-balance-chemical-equations/"), ("Online & summer SCH4U", "Guide", "/sch4u-online-course-help/")],
    },
    {
        "slug": "is-mhf4u-hard", "kind": "guide", "card": "Grade 12 Advanced Functions",
        "title": "Is MHF4U Hard? Grade 12 Advanced Functions Explained | QueensCoaching",
        "desc": "Is MHF4U (Grade 12 Advanced Functions) hard? What makes it challenging, the hardest units, warning signs, how it connects to Calculus (MCV4U), and how to do well. A guide for Ontario families.",
        "h1": "Is MHF4U hard? Grade 12 Advanced Functions explained",
        "sub": "A plain-English guide for Ontario parents and students: what makes Advanced Functions challenging, where students get stuck, and how to do well.",
        "answer": "MHF4U is one of the more demanding Grade 12 math courses because it brings together everything from Grade 11 Functions and adds logarithms, radians and rational functions. Students who are solid on MCR3U functions, factoring and trigonometry usually manage it well with regular practice.",
        "sections": [
            ("What is MHF4U?", """<p>MHF4U is the Ontario Grade 12 Advanced Functions course, University Preparation. Its prerequisite is Grade 11 Functions (MCR3U), or Grade 12 Mathematics for College Technology (MCT4C). It must be taken before or at the same time as Calculus and Vectors (MCV4U). It has four strands:</p>
<ul><li><strong>Exponential and Logarithmic Functions</strong>: logarithms, their laws, and solving exponential equations</li>
<li><strong>Trigonometric Functions</strong>: radians, trig graphs, identities and trig equations</li>
<li><strong>Polynomial and Rational Functions</strong>: polynomial graphs, factoring, inequalities and asymptotes</li>
<li><strong>Characteristics of Functions</strong>: rates of change and combining functions</li></ul>
<p>See the full <a href="/mhf4u-advanced-functions-tutor-ottawa/">MHF4U course page</a> for how we coach each unit.</p>"""),
            ("Why do students find MHF4U hard?", """<ul><li><strong>It assumes Grade 11 is solid.</strong> Transformations, factoring and trig ratios from MCR3U are used in every unit.</li>
<li><strong>Logarithms are new.</strong> They work "backwards" from exponents, which feels unfamiliar at first.</li>
<li><strong>Radians and identities.</strong> Switching from degrees to radians and proving trig identities need a new way of thinking.</li>
<li><strong>More abstract questions.</strong> Many questions ask students to explain or prove, not just calculate.</li></ul>"""),
            ("Which MHF4U units are hardest?", """<div class="table-wrap"><table class="compare"><thead><tr><th>Unit</th><th>What students find tricky</th><th>The basics behind it</th></tr></thead><tbody>
<tr><td>Polynomial functions</td><td>Factoring higher-degree polynomials, sketching from factors</td><td>Grade 10 and 11 factoring</td></tr>
<tr><td>Rational functions</td><td>Asymptotes, inequalities, sign charts</td><td>Fractions with variables, factoring</td></tr>
<tr><td>Trigonometric functions</td><td>Radians, identities, trig equations</td><td>MCR3U trig ratios and transformations</td></tr>
<tr><td>Exponential and logarithmic</td><td>Log laws, solving with logs</td><td>Exponent laws</td></tr>
<tr><td>Characteristics of functions</td><td>Rates of change, combining functions</td><td>Function notation, slope</td></tr>
</tbody></table></div>"""),
            ("Signs your teen needs help in MHF4U", """<ul><li>They can follow examples in class but get stuck on new questions</li>
<li>Factoring or exponent laws still cause mistakes</li>
<li>Trig identities feel like guessing</li>
<li>Marks drop in the logarithms or rational functions unit</li></ul>"""),
            ("How to do well in MHF4U", """<ul><li><strong>Refresh MCR3U first</strong>, especially transformations, factoring and trig ratios.</li>
<li><strong>Practise a little every day.</strong> Advanced Functions rewards steady practice more than long study sessions.</li>
<li><strong>Keep a page of laws and identities</strong> and use it until it is memorized.</li>
<li><strong>Explain each step in words.</strong> It prepares students for "show" and "prove" questions.</li></ul>"""),
            ("MHF4U and MCV4U (Calculus)", """<p>MHF4U is the foundation for Calculus and Vectors (MCV4U), which many Ontario engineering, math, science and business programs require. Weak MHF4U skills, especially in rational functions and trigonometry, are the most common reason students struggle in Calculus. See our <a href="/mcv4u-calculus-vectors-tutor-ottawa/">MCV4U course page</a>.</p>"""),
            ("What parents can do", """<ul><li>Ask your teen which unit felt hardest in Grade 11 Functions. That is usually where MHF4U gaps start.</li>
<li>Encourage short daily practice instead of last-minute cramming.</li>
<li>Get help at the start of the course if university programs need MHF4U or MCV4U.</li>
<li>Book a free assessment. We check the MCR3U skills MHF4U depends on and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Is MHF4U harder than MCR3U?", "Most students find it harder because it builds on everything in MCR3U and adds logarithms, radians and rational functions. Strong MCR3U skills make the jump much smaller."),
            ("Do I need MHF4U for university?", "Many Ontario engineering, math, science and business programs require MHF4U, and it must come before or alongside MCV4U. Check each program's admission requirements."),
            ("Can I take MHF4U and MCV4U at the same time?", "Ontario allows MHF4U to be taken before or at the same time as MCV4U. Schools decide on scheduling, so ask your guidance counsellor."),
            ("Can you help with MHF4U taken online or in summer school?", "Yes. We follow the same Ontario curriculum whether MHF4U is taken in day school, summer school or online."),
        ],
        "related": [("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("Online & summer MHF4U", "Guide", "/mhf4u-online-course-help/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("Is MCR3U hard?", "Guide", "/is-mcr3u-hard/")],
    },
    {
        "slug": "exponent-laws-guide", "kind": "guide", "card": "Grade 9–12 Math", "published": "2026-11-15", "updated": "2026-12-04", 
        "title": "Exponent Laws: Rules, Examples & Practice Questions (Grades 9–12) | QueensCoaching",
        "desc": "All the exponent laws in one table, with examples and practice questions with answers: product, quotient, power, zero, negative and rational exponents. Where they appear in Ontario MTH1W, MPM2D, MCR3U and MHF4U, and the mistakes that cost marks.",
        "h1": "Exponent laws: rules, examples and practice questions",
        "sub": "A plain-English guide for Ontario students and parents: every exponent law with an example, where each one shows up in high school math, and the mistakes that cost the most marks.",
        "answer": "Exponent laws are shortcuts for working with powers. When you multiply powers with the same base you add the exponents, when you divide you subtract them, and when you raise a power to a power you multiply them. Zero, negative and fractional exponents follow from these same rules, and they matter in every Ontario math course from Grade 9 to Grade 12.",
        "sections": [
            ("Exponent laws at a glance", """<div class="table-wrap"><table class="compare"><thead><tr><th>Law</th><th>Rule</th><th>Example</th></tr></thead><tbody>
<tr><td>Product law</td><td>a<sup>m</sup> × a<sup>n</sup> = a<sup>m+n</sup></td><td>x<sup>3</sup> × x<sup>4</sup> = x<sup>7</sup></td></tr>
<tr><td>Quotient law</td><td>a<sup>m</sup> ÷ a<sup>n</sup> = a<sup>m−n</sup> (a ≠ 0)</td><td>5<sup>6</sup> ÷ 5<sup>2</sup> = 5<sup>4</sup></td></tr>
<tr><td>Power of a power</td><td>(a<sup>m</sup>)<sup>n</sup> = a<sup>mn</sup></td><td>(y<sup>2</sup>)<sup>5</sup> = y<sup>10</sup></td></tr>
<tr><td>Power of a product</td><td>(ab)<sup>n</sup> = a<sup>n</sup>b<sup>n</sup></td><td>(2x)<sup>3</sup> = 8x<sup>3</sup></td></tr>
<tr><td>Power of a quotient</td><td>(a/b)<sup>n</sup> = a<sup>n</sup>/b<sup>n</sup> (b ≠ 0)</td><td>(x/3)<sup>2</sup> = x<sup>2</sup>/9</td></tr>
<tr><td>Zero exponent</td><td>a<sup>0</sup> = 1 (a ≠ 0)</td><td>7<sup>0</sup> = 1</td></tr>
<tr><td>Negative exponent</td><td>a<sup>−n</sup> = 1/a<sup>n</sup> (a ≠ 0)</td><td>2<sup>−3</sup> = 1/8</td></tr>
<tr><td>Rational exponent</td><td>a<sup>1/n</sup> = ⁿ√a, and a<sup>m/n</sup> = (ⁿ√a)<sup>m</sup></td><td>8<sup>2/3</sup> = (∛8)<sup>2</sup> = 4</td></tr>
</tbody></table></div>
<p>The product, quotient and power laws only work when the <strong>bases are the same</strong>. 2<sup>3</sup> × 3<sup>2</sup> cannot be combined into one power; you work out each part: 8 × 9 = 72.</p>"""),
            ("What is an exponent?", """<p>A power has a <strong>base</strong> and an <strong>exponent</strong>. In 2<sup>5</sup>, the base is 2 and the exponent is 5, which means 2 × 2 × 2 × 2 × 2 = 32. The exponent tells you how many times the base is used as a factor.</p>
<p>Every exponent law comes from that one idea. If your teen ever forgets a law, they can write the powers out the long way and see the pattern again. That habit alone fixes many mistakes.</p>"""),
            ("Where do exponent laws show up in Ontario math?", """<ul><li><strong>Grade 9 (MTH1W):</strong> the Number strand introduces powers and the patterns behind the exponent laws.</li>
<li><strong>Grade 10 (MPM2D):</strong> exponent laws are used constantly when expanding, simplifying and factoring expressions such as 3x<sup>2</sup>(2x − 5) in the quadratics unit.</li>
<li><strong>Grade 11 (MCR3U):</strong> the Exponential Functions strand extends the laws to zero, negative and rational exponents, then uses them for exponential growth and decay.</li>
<li><strong>Grade 12 (MHF4U and MCV4U):</strong> logarithms are built directly on exponent laws, and the power rule for derivatives in Calculus depends on rewriting roots and fractions as exponents.</li>
<li><strong>Science:</strong> scientific notation in Chemistry and Physics, such as (3.0 × 10<sup>8</sup>) × (2.0 × 10<sup>−3</sup>) = 6.0 × 10<sup>5</sup>, is exponent laws in action.</li></ul>
<p>This is why a shaky Grade 9 or 10 skill often shows up as a low mark in Grade 11 Functions. See our <a href="/mcr3u-functions-tutor-ottawa/">MCR3U course page</a> for how we coach that unit.</p>"""),
            ("Why are negative and zero exponents confusing?", """<p>Most students accept the product and quotient laws quickly. Zero and negative exponents feel strange because you cannot "use 2 as a factor −3 times". The quotient law explains them:</p>
<ul><li>5<sup>3</sup> ÷ 5<sup>3</sup> = 1, and the quotient law gives 5<sup>3−3</sup> = 5<sup>0</sup>. So 5<sup>0</sup> must equal 1.</li>
<li>5<sup>2</sup> ÷ 5<sup>5</sup> = 1/5<sup>3</sup>, and the quotient law gives 5<sup>2−5</sup> = 5<sup>−3</sup>. So 5<sup>−3</sup> = 1/5<sup>3</sup> = 1/125.</li></ul>
<p>A negative exponent means "take the reciprocal". It never makes the answer negative on its own.</p>"""),
            ("The most common exponent mistakes", """<ul><li><strong>Multiplying exponents instead of adding:</strong> x<sup>3</sup> × x<sup>4</sup> is x<sup>7</sup>, not x<sup>12</sup>.</li>
<li><strong>Forgetting the coefficient:</strong> (2x<sup>3</sup>)<sup>2</sup> is 4x<sup>6</sup>, not 2x<sup>6</sup>. The 2 is squared too.</li>
<li><strong>Treating a negative exponent as a negative number:</strong> 2<sup>−3</sup> is 1/8, not −8.</li>
<li><strong>Mixing up −3<sup>2</sup> and (−3)<sup>2</sup>:</strong> −3<sup>2</sup> = −9, but (−3)<sup>2</sup> = 9. Brackets decide what is squared.</li>
<li><strong>Spreading an exponent over addition:</strong> (a + b)<sup>2</sup> is a<sup>2</sup> + 2ab + b<sup>2</sup>, not a<sup>2</sup> + b<sup>2</sup>. Exponent laws work over multiplication, not addition.</li>
<li><strong>Combining different bases:</strong> 2<sup>3</sup> × 3<sup>2</sup> is not 6<sup>5</sup>.</li></ul>"""),
            ("How to master exponent laws", """<ul><li><strong>Learn the "why", not just the rule.</strong> Writing x<sup>3</sup> × x<sup>4</sup> out as seven x's makes the product law obvious and easy to remember.</li>
<li><strong>Do one step at a time.</strong> Simplify coefficients first, then each variable, then deal with negative exponents last.</li>
<li><strong>Turn roots into exponents.</strong> In Grade 11 and 12, writing √x as x<sup>1/2</sup> makes most questions easier.</li>
<li><strong>Practise mixed questions.</strong> Tests mix all the laws together, so practice should too.</li>
<li><strong>Check with numbers.</strong> If unsure, test the rule with small numbers, like 2<sup>2</sup> × 2<sup>3</sup> = 4 × 8 = 32 = 2<sup>5</sup>.</li></ul>"""),
            ("Practice questions (with answers)", """<p>Try these without a calculator, then open each answer to check.</p>
<ol><li>Simplify x<sup>5</sup> × x<sup>3</sup></li>
<li>Simplify (3a<sup>2</sup>)<sup>3</sup></li>
<li>Simplify 12x<sup>7</sup> ÷ 4x<sup>2</sup></li>
<li>Evaluate 4<sup>−2</sup></li>
<li>Evaluate 27<sup>2/3</sup></li>
<li>Solve 2<sup>x+1</sup> = 32</li></ol>
<details><summary>Show answers</summary><ol>
<li>x<sup>8</sup> (same base, so add the exponents: 5 + 3)</li>
<li>27a<sup>6</sup> (cube the 3 as well as the a<sup>2</sup>)</li>
<li>3x<sup>5</sup> (divide the coefficients, subtract the exponents)</li>
<li>1/16 (a negative exponent means the reciprocal: 1/4<sup>2</sup>)</li>
<li>9 (the cube root of 27 is 3, and 3<sup>2</sup> = 9)</li>
<li>x = 4 (32 = 2<sup>5</sup>, so x + 1 = 5)</li></ol></details>
<p>Got all six? The basics are solid. Missed two or more? That is usually a Grade 9 or 10 gap, and it will show up again in Grade 11 Functions.</p>"""),
            ("What parents can do", """<p>You do not need to remember the rules to help:</p>
<ul><li>Ask your teen to explain why x<sup>0</sup> = 1. If they can explain it, they understand it; if not, that is a gap worth fixing.</li>
<li>Encourage ten minutes of mixed practice a few times a week rather than one long session before a test.</li>
<li>Watch for exponent mistakes in Grade 10 and 11 tests. They often look like "careless errors" but are really a missing foundation.</li>
<li>Book a free assessment. We check exponent laws and the other Grade 9 and 10 skills later courses depend on, then send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Which grade learns exponent laws in Ontario?", "Powers and the patterns behind the exponent laws start in Grade 9 Math (MTH1W). They are used throughout Grade 10 (MPM2D) and extended to negative and rational exponents in Grade 11 Functions (MCR3U)."),
            ("Why does anything to the power of zero equal 1?", "Because dividing a power by itself gives 1, and the quotient law gives an exponent of zero. For example, 4 cubed divided by 4 cubed is 1, and it is also 4 to the power of 0. The rule applies to any non-zero base."),
            ("What are the 7 exponent laws?", "The main laws are the product law, quotient law, power of a power, power of a product, power of a quotient, zero exponent and negative exponent. Rational (fractional) exponents extend them to roots. The table at the top of this page shows each one with an example."),
            ("Do exponent laws matter in Grade 12?", "Yes. Logarithms in MHF4U are built on exponent laws, and the power rule for derivatives in MCV4U depends on writing roots and fractions as exponents."),
            ("Can you help if my child keeps making exponent mistakes?", "Yes. We find exactly which law or step is causing the errors and fix it while covering the current course, 1-on-1 in Ottawa or online."),
        ],
        "related": [("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("MPM2D", "Grade 10 Math", "/mpm2d-math-tutor-ottawa/"), ("MTH1W", "Grade 9 Math", "/mth1w-grade-9-math-tutor-ottawa/"), ("Is MHF4U hard?", "Guide", "/is-mhf4u-hard/"), ("Math", "Tutor in Ottawa", "/math-tutor-ottawa/"), ("EQAO Grade 9 Math", "Guide", "/how-to-prepare-for-eqao-grade-9-math/")],
    },
    {
        "slug": "is-mcv4u-hard", "kind": "guide", "card": "Grade 12 Calculus", "published": "2026-11-15",
        "title": "Is MCV4U Hard? Grade 12 Calculus & Vectors Explained | QueensCoaching",
        "desc": "Is MCV4U (Grade 12 Calculus and Vectors) hard? What makes it challenging, the hardest units, warning signs, how it connects to Advanced Functions (MHF4U) and university, and how to do well. A guide for Ontario families.",
        "h1": "Is Grade 12 Calculus (MCV4U) hard?",
        "sub": "A plain-English guide for Ontario parents and students: what makes Calculus and Vectors challenging, where students get stuck, and how to do well.",
        "answer": "MCV4U is often called the most challenging Grade 12 math course, because it uses everything from earlier math and adds two new topics: calculus and 3D vectors. The calculus ideas are usually not the hardest part. Most lost marks come from algebra, exponents and trigonometry, so students with solid MHF4U skills and steady practice usually do well.",
        "sections": [
            ("What is MCV4U?", """<p>MCV4U is the Ontario Grade 12 Calculus and Vectors course, University Preparation. Advanced Functions (MHF4U) must be taken before it or at the same time. It has three strands:</p>
<ul><li><strong>Rate of Change</strong>: limits, instantaneous rates of change and the definition of the derivative</li>
<li><strong>Derivatives and Their Applications</strong>: derivative rules, curve sketching, and optimization and related problems</li>
<li><strong>Geometry and Algebra of Vectors</strong>: vectors in two and three dimensions, dot and cross products, and lines and planes in space</li></ul>
<p>See the full <a href="/mcv4u-calculus-vectors-tutor-ottawa/">MCV4U course page</a> for how we coach each strand.</p>"""),
            ("Why do students find MCV4U hard?", """<ul><li><strong>It uses all earlier math at once.</strong> A single derivative question can need factoring, exponent laws, fractions and trig in the same solution.</li>
<li><strong>Limits are a new way of thinking.</strong> The idea of "getting closer and closer" feels abstract at first.</li>
<li><strong>It is really two courses in one.</strong> Calculus and vectors use different skills, and the vectors strand asks students to picture lines and planes in 3D.</li>
<li><strong>Word problems.</strong> Optimization questions ask students to build the equation themselves before they can use calculus.</li>
<li><strong>The pace.</strong> Many students take MCV4U at the same time as MHF4U, SPH4U and SCH4U, in the semester that counts for university applications.</li></ul>"""),
            ("Which MCV4U units are hardest?", """<div class="table-wrap"><table class="compare"><thead><tr><th>Unit</th><th>What students find tricky</th><th>The basics behind it</th></tr></thead><tbody>
<tr><td>Limits and rates of change</td><td>Evaluating limits, the first-principles definition</td><td>Factoring, rational expressions, slope</td></tr>
<tr><td>Derivative rules</td><td>Chain rule, quotient rule, simplifying answers</td><td>Exponent laws, fractions with variables</td></tr>
<tr><td>Curve sketching</td><td>Putting first and second derivatives together</td><td>Solving polynomial equations, sign charts</td></tr>
<tr><td>Optimization</td><td>Setting up the equation from a word problem</td><td>Area, volume and perimeter formulas</td></tr>
<tr><td>Derivatives of exponential and trig functions</td><td>Combining rules, special values</td><td>MHF4U logarithms, radians and trig</td></tr>
<tr><td>Vectors, lines and planes</td><td>Picturing 3D, equations of lines and planes, intersections</td><td>Trigonometry, solving systems of equations</td></tr>
</tbody></table></div>
<p>Many students who struggle with calculus are really struggling with algebra. Our <a href="/exponent-laws-guide/">exponent laws guide</a> covers one of the most common gaps.</p>"""),
            ("Signs your teen needs help in MCV4U", """<ul><li>They understand the calculus idea but get the algebra wrong</li>
<li>Marks drop when the chain rule or optimization starts</li>
<li>Word problems feel impossible to start</li>
<li>The vectors strand feels like a completely different course</li>
<li>Homework takes hours, especially alongside MHF4U</li></ul>
<p>Each of these usually points to a specific gap, often from MHF4U or Grade 11, rather than the whole course.</p>"""),
            ("How to do well in MCV4U", """<ul><li><strong>Refresh MHF4U and MCR3U algebra first</strong>: factoring, exponent laws, rational expressions and trig.</li>
<li><strong>Learn each derivative rule with plenty of practice</strong> before mixing them together.</li>
<li><strong>Draw a picture for every word problem</strong> and write what each variable means.</li>
<li><strong>Treat vectors as their own unit.</strong> Sketch in 3D, and keep a page of formulas for dot and cross products, lines and planes.</li>
<li><strong>Do practice tests under time</strong> before every unit test and the final exam, then review every mistake.</li></ul>"""),
            ("Should your teen take MCV4U if math feels hard?", """<p>If a program your teen is considering requires MCV4U, a hard MHF4U year is a reason to prepare, not a reason to drop the course. The usual fix is to close the specific gaps first, such as factoring, rational expressions or trig, in the summer or the first weeks of the semester. If no program on their list needs it, talk with the guidance counsellor about whether another Grade 12 course is a better fit, such as <a href="/mdm4u-data-management-tutor-ottawa/">Data Management (MDM4U)</a>.</p>"""),
            ("MCV4U and university", """<p>Many Ontario engineering programs, and many math, physical science, computer science and business programs, list MCV4U as a requirement. Some programs that do not require it still recommend it. Requirements differ by program and university, so always check each program's admission page. Our guide <a href="/grade-12-courses-for-university-ontario/">Which Grade 12 courses do I need for university?</a> explains how to plan.</p>"""),
            ("What parents can do", """<ul><li>Check which university programs your teen is considering and whether they list MCV4U.</li>
<li>Ask which MHF4U unit felt hardest. That is usually where MCV4U trouble starts.</li>
<li>If MHF4U and MCV4U are in the same semester, plan support from the first week.</li>
<li>Book a free assessment. We check the algebra, exponent and trig skills MCV4U depends on and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Is MCV4U harder than MHF4U?", "Most students find MCV4U harder, because it builds on MHF4U and adds calculus and 3D vectors. Students with strong MHF4U skills often find the jump smaller than expected."),
            ("What is the hardest part of MCV4U?", "For many students it is optimization word problems and the vectors, lines and planes strand. In most cases the real difficulty is the algebra behind the calculus."),
            ("Can you take MCV4U and MHF4U at the same time?", "Yes. The Ontario curriculum allows MHF4U to be taken before or at the same time as MCV4U. Many students find it easier to finish MHF4U first. Your school decides on scheduling."),
            ("Can you help with MCV4U taken online or in summer school?", "Yes. We follow the same Ontario curriculum whether MCV4U is taken in day school, summer school or online."),
        ],
        "related": [("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("Is MHF4U hard?", "Guide", "/is-mhf4u-hard/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("Math", "Tutor in Ottawa", "/math-tutor-ottawa/"), ("Online & summer MCV4U", "Guide", "/mcv4u-online-course-help/")],
    },
    {
        "slug": "grade-12-courses-for-university-ontario", "kind": "guide", "card": "University planning", "published": "2026-11-15", "updated": "2026-12-04", 
        "title": "Grade 12 Courses Needed for University in Ontario (Parent Guide) | QueensCoaching",
        "desc": "Which Grade 12 courses Ontario universities usually ask for, by program: engineering, health sciences, nursing, life sciences, computer science and business. Grade 11 prerequisites, the top 6 average, and when to start planning.",
        "h1": "Grade 12 courses needed for university in Ontario",
        "sub": "A plain-English planning guide for Ontario families: the Grade 12 courses engineering, health science, science and business programs usually ask for, the Grade 11 courses that lead to them, and when to start planning.",
        "cta": ('<div class="inline-cta"><p>Planning Grade 11 and 12 math and science? A free assessment checks the foundations behind these courses, '
                'and we talk through which courses lead where. Written plan within 24 hours.</p><a class="btn btn-gold" href="/book/">Book Free Assessment</a></div>'),
        "answer": "Most Ontario engineering programs ask for Grade 12 English (ENG4U), Advanced Functions (MHF4U), Calculus and Vectors (MCV4U), Chemistry (SCH4U) and Physics (SPH4U). Health science, nursing and life science programs usually ask for English, Biology (SBI4U), Chemistry (SCH4U) and at least one Grade 12 math. Requirements differ by program and university, so always confirm each one before choosing courses.",
        "sections": [
            ("Quick answer: Grade 12 courses by program", """<div class="table-wrap"><table class="compare"><thead><tr><th>Program area</th><th>Grade 12 courses usually asked for</th></tr></thead><tbody>
<tr><td>Almost every program</td><td>ENG4U English</td></tr>
<tr><td>Engineering</td><td>ENG4U, MHF4U, MCV4U, SCH4U, SPH4U</td></tr>
<tr><td>Health sciences, nursing, life sciences</td><td>ENG4U, SBI4U, SCH4U and at least one Grade 12 math (often MHF4U)</td></tr>
<tr><td>Computer science</td><td>ENG4U, MHF4U and MCV4U, at many universities</td></tr>
<tr><td>Business and commerce</td><td>ENG4U and MHF4U; some also ask for MCV4U or MDM4U</td></tr>
</tbody></table></div>
<p>These are common patterns, not official rules. Requirements change and differ by university and program, so always confirm on ouinfo.ca and each university's admission page.</p>"""),
            ("How Ontario university admission works", """<p>Ontario universities usually look at two things:</p>
<ul><li><strong>Program prerequisites</strong>: specific Grade 12 University (U) or University/College (M) courses that a program requires, such as MCV4U for engineering.</li>
<li><strong>An admission average</strong>: many universities calculate it from your six best Grade 12 U or M courses, including the required ones.</li></ul>
<p>Grade 12 English (ENG4U) is required by almost every university program. Our guide <a href="/top-6-average-ontario-university/">How the top 6 average works</a> explains the calculation with an example. The best place to check exact requirements is each university's admission page and the Ontario Universities' Info site (ouinfo.ca).</p>"""),
            ("Courses engineering programs usually ask for", """<div class="table-wrap"><table class="compare"><thead><tr><th>Grade 12 course</th><th>Usually</th><th>Grade 11 course before it</th></tr></thead><tbody>
<tr><td>ENG4U English</td><td>Required</td><td>ENG3U</td></tr>
<tr><td><a href="/mhf4u-advanced-functions-tutor-ottawa/">MHF4U Advanced Functions</a></td><td>Required</td><td><a href="/mcr3u-functions-tutor-ottawa/">MCR3U Functions</a></td></tr>
<tr><td><a href="/mcv4u-calculus-vectors-tutor-ottawa/">MCV4U Calculus &amp; Vectors</a></td><td>Required</td><td>MHF4U (before or at the same time)</td></tr>
<tr><td><a href="/sch4u-chemistry-tutor-ottawa/">SCH4U Chemistry</a></td><td>Required at most universities</td><td><a href="/sch3u-chemistry-tutor-ottawa/">SCH3U Chemistry</a></td></tr>
<tr><td><a href="/sph4u-physics-tutor-ottawa/">SPH4U Physics</a></td><td>Required at most universities</td><td><a href="/sph3u-physics-tutor-ottawa/">SPH3U Physics</a></td></tr>
</tbody></table></div>
<p>Some engineering programs accept a different science in place of Chemistry or Physics, and some recommend Computer Science or Biology. Check each program.</p>"""),
            ("Courses health science, nursing and life science programs usually ask for", """<div class="table-wrap"><table class="compare"><thead><tr><th>Grade 12 course</th><th>Usually</th><th>Grade 11 course before it</th></tr></thead><tbody>
<tr><td>ENG4U English</td><td>Required</td><td>ENG3U</td></tr>
<tr><td><a href="/sbi4u-biology-tutor-ottawa/">SBI4U Biology</a></td><td>Required by most</td><td><a href="/sbi3u-biology-tutor-ottawa/">SBI3U Biology</a></td></tr>
<tr><td><a href="/sch4u-chemistry-tutor-ottawa/">SCH4U Chemistry</a></td><td>Required by most</td><td><a href="/sch3u-chemistry-tutor-ottawa/">SCH3U Chemistry</a></td></tr>
<tr><td>A Grade 12 math (often MHF4U)</td><td>Required by most</td><td>MCR3U (for MHF4U)</td></tr>
<tr><td>MCV4U, MDM4U or SPH4U</td><td>Required or recommended by some</td><td>Varies</td></tr>
</tbody></table></div>
<p>Health science programs vary more than engineering. Some ask for a second math course or Physics; others ask only for one math. Kinesiology and life science programs are often similar to health sciences.</p>"""),
            ("Why planning has to start in Grade 10", """<p>Every Grade 12 science and math course in the tables has a Grade 11 prerequisite, and those have Grade 10 prerequisites:</p>
<ul><li><strong>Science:</strong> <a href="/snc2d-grade-10-science-tutor-ottawa/">SNC2D Grade 10 Science</a> leads to SCH3U, SPH3U and SBI3U, which lead to SCH4U, SPH4U and SBI4U.</li>
<li><strong>Math:</strong> <a href="/mpm2d-math-tutor-ottawa/">MPM2D Grade 10 Math</a> leads to MCR3U, then MHF4U, then MCV4U.</li></ul>
<p>If a Grade 11 course is skipped, the Grade 12 course is usually not available without making it up, for example in summer school. That is why course choices in Grade 10 and 11 matter so much.</p>"""),
            ("What if your teen is not sure yet?", """<p>Many Grade 10 and 11 students do not know yet whether they want engineering, health sciences or something else. That is normal. The safest plan is to keep doors open: take SCH3U, SPH3U, SBI3U and MCR3U in Grade 11 if the timetable allows, because they lead to the Grade 12 courses most science, engineering and health programs ask for. It is much easier to drop a Grade 12 course later than to make up a missing Grade 11 prerequisite.</p>
<p>College programs in health, technology and the trades have their own requirements, often Grade 12 College (C) or University (U) courses such as SCH4C or MAP4C. Check each college program's admission page.</p>"""),
            ("Is it the courses or the marks that matter?", """<p>Both. Having the right courses gets an application considered, and the marks in those courses often carry the most weight. Competitive programs may also look at supplementary applications. A strong foundation in Grade 11 chemistry, physics and functions usually makes the Grade 12 marks much easier to earn. Our guides <a href="/is-mhf4u-hard/">Is MHF4U hard?</a>, <a href="/is-mcv4u-hard/">Is MCV4U hard?</a> and <a href="/sch3u-vs-sch4u/">SCH3U vs SCH4U</a> explain where students usually need help.</p>"""),
            ("What parents can do", """<ul><li>Make a short list of programs your teen is curious about, and look up their prerequisites together on ouinfo.ca.</li>
<li>Check that the Grade 11 courses on the timetable lead to every Grade 12 course those programs need.</li>
<li>Talk with your teen's guidance counsellor about timing, summer school and course load.</li>
<li>Look at which math and science courses feel hardest now, and get help early, before the Grade 12 marks that count.</li>
<li>Book a free assessment. We check the math and science foundations behind the Grade 12 courses and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Do I need both MHF4U and MCV4U for engineering?", "For most Ontario engineering programs, yes. MCV4U is usually required, and MHF4U must be taken before or at the same time as it. Always check each program's admission requirements."),
            ("Do health science programs need Physics?", "Some do and many do not. Most ask for Biology, Chemistry and at least one Grade 12 math. Check each program, since health science requirements vary widely."),
            ("Can I take a Grade 12 course in summer school or online?", "Many students do. Some competitive programs look at when and how courses were taken, so check the program's admission page and talk with your guidance counsellor."),
            ("What Grade 12 courses do I need for university in Ontario?", "Almost every Ontario university program asks for Grade 12 English (ENG4U), plus program-specific U or M courses: for example MHF4U and MCV4U for engineering and computer science, and SBI4U and SCH4U for health sciences. Always check each program's requirements on ouinfo.ca."),
            ("Does QueensCoaching help with course planning?", "We are a tutoring service, not a guidance office, but in the free assessment we can talk through which math and science courses lead where. Your school's guidance counsellor and each university are the official sources."),
        ],
        "related": [("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("SBI4U", "Grade 12 Biology", "/sbi4u-biology-tutor-ottawa/"), ("Is MCV4U hard?", "Guide", "/is-mcv4u-hard/"), ("Top 6 average", "Guide", "/top-6-average-ontario-university/"), ("Summer & online credits", "Guide", "/summer-school-online-credits-university-admission/"), ("Is SBI4U hard?", "Guide", "/is-sbi4u-hard/")],
    },
    {
        "slug": "chemistry-tutor-ottawa", "kind": "hub", "card": "Grade 11 & 12 Chemistry",
        "title": "Private & Online Chemistry Tutor in Ottawa: Grade 11–12 | QueensCoaching",
        "desc": "Private 1-on-1 Chemistry tutoring in Ottawa, in person or live online, for Grade 11 and 12: SCH3U, SCH4U and SCH4C. January exam prep, personalized notes and every practice test corrected. Book a free assessment.",
        "h1": "Private &amp; online chemistry tutor in Ottawa",
        "sub": "Our signature program: private 1-on-1 Grade 11 and 12 Chemistry coaching (SCH3U, SCH4U and SCH4C), in person across Ottawa or live online. We fix the basics while we cover the curriculum.",
        "answer": "QueensCoaching offers private 1-on-1 Grade 11 and 12 Chemistry tutoring in Ottawa, in person or live online, following the Ontario curriculum unit by unit. Every student starts with a free assessment, then gets a written plan within 24 hours, personalized notes, stationery and corrected practice tests.",
        "cta": ('<div class="inline-cta"><p>Stuck on the mole, stoichiometry or equilibrium? A free assessment finds the exact gaps, '
                'and you get a written plan within 24 hours.</p><a class="btn btn-gold" href="/book/">Book Free Assessment</a></div>'),
        "sections": [
            ("Chemistry courses we coach", """<div class="grid" style="margin-top:8px">
<article class="card card-feature"><span class="tag">SCH3U</span><h3>Grade 11 Chemistry</h3><p>Bonding, reactions, the mole, solutions and gases.</p><a class="card-link" href="/sch3u-chemistry-tutor-ottawa/">View SCH3U →</a></article>
<article class="card card-feature"><span class="tag">SCH4U</span><h3>Grade 12 Chemistry</h3><p>Organic, structure and properties, energy and rates, equilibrium, electrochemistry.</p><a class="card-link" href="/sch4u-chemistry-tutor-ottawa/">View SCH4U →</a></article>
<article class="card card-feature"><span class="tag">SCH4C</span><h3>Grade 12 College Chemistry</h3><p>Practical chemistry for college pathways.</p><a class="card-link" href="/sch4c-college-chemistry-tutor-ottawa/">View SCH4C →</a></article>
</div>"""),
            ("Private 1-on-1 chemistry tutoring", """<p>Every session is private: one coach and one student, never a group. That matters in Chemistry, because most lost marks come from one or two specific gaps, such as writing formulas, balancing equations or unit conversions, that a classroom cannot slow down for.</p>
<ul><li><strong>Built around your teen's course:</strong> we follow their SCH3U, SCH4U or SCH4C unit, teacher's pace and upcoming tests.</li>
<li><strong>Gaps first:</strong> the free assessment checks the Grade 10 Science and Math skills chemistry depends on.</li>
<li><strong>Clear for parents:</strong> a written plan within 24 hours, then a monthly progress note.</li></ul>"""),
            ("Why Chemistry is our signature program", """<p>Chemistry is where many students hit a wall, and it opens the door to health, science and engineering programs. Founder and lead coach <a href="/about-harleen-kaur/">Harleen Kaur</a> is a current private high school teacher who teaches Chemistry, Biology and Math, and holds a B.Sc. and M.Sc. with a background in pharmacy. She personally coaches Grade 11 and 12 Chemistry.</p>
<ul><li>A starting check of Grade 10 Science and Math gaps</li>
<li>Personalized notes for every unit, kept in a binder</li>
<li>All stationery included</li>
<li>Practice tests before every school test and the final exam</li>
<li>Stoichiometry and equation-balancing drills</li>
<li>A monthly progress note for parents</li></ul>"""),
            ("Online chemistry tutoring for Ottawa students", """<p>Busy timetable, winter roads or a long drive? Ottawa students can take the same private Chemistry coaching live online:</p>
<ul><li>Live video with a shared whiteboard, so the coach sees every step of a stoichiometry or equilibrium problem as it is written</li>
<li>Personalized notes and corrected practice tests sent digitally</li>
<li>Easy to switch between in-person and online sessions</li></ul>
<p>Students outside Ottawa can see our <a href="/online-chemistry-tutor-ontario/">online Chemistry tutoring for Ontario</a>.</p>"""),
            ("January exam prep for SCH3U and SCH4U", """<p>Semester 1 exams usually fall in late January, and Chemistry finals pull every unit together. A typical exam-prep plan:</p>
<ul><li><strong>Find the weak units first</strong> with a short diagnostic, not a full re-teach of the course.</li>
<li><strong>SCH3U:</strong> naming and formulas, balancing equations, the mole and stoichiometry, solution concentration and the gas laws.</li>
<li><strong>SCH4U:</strong> organic naming and reactions, energy changes and rates, equilibrium and K calculations, and electrochemistry.</li>
<li><strong>Timed practice exams</strong>, corrected, with every mistake redone.</li></ul>
<p>Exam dates and formats vary by school, so we start from your teen's own schedule. Our guide <a href="/how-to-prepare-for-january-exams/">How to prepare for January exams</a> has a four-week plan.</p>"""),
            ("In person across Ottawa, or online", """<p>We coach Chemistry students in person in <a href="/tutor-kanata-ottawa/">Kanata</a>, <a href="/tutor-barrhaven-ottawa/">Barrhaven</a>, <a href="/tutor-orleans-ottawa/">Orléans</a>, <a href="/tutor-nepean-ottawa/">Nepean</a>, <a href="/tutor-stittsville-ottawa/">Stittsville</a>, <a href="/tutor-findlay-creek-ottawa/">Findlay Creek</a> and <a href="/tutor-riverside-south-ottawa/">Riverside South</a>, and live online anywhere. See <a href="/online-chemistry-tutor-ontario/">online Chemistry tutoring</a>.</p>"""),
            ("Parent guides", """<p>Start with our plain-English guides: <a href="/is-sch3u-hard/">Is SCH3U hard?</a> and <a href="/sch3u-vs-sch4u/">SCH3U vs SCH4U</a>.</p>"""),
        ],
        "faq": [
            ("Which Chemistry courses do you tutor?", "Grade 11 SCH3U, Grade 12 SCH4U and Grade 12 College SCH4C, plus Grade 9 and 10 Science. We also coach AP, IB and GCSE Chemistry online."),
            ("Is tutoring 1-on-1?", "Yes. Every session is one coach and one student, in person in Ottawa or live online."),
            ("How much does Chemistry tutoring cost?", "Every student's needs are different, so we share pricing after the free assessment, along with a written plan."),
            ("Can you help with Waterloo chemistry contests?", "Yes. We offer optional practice for the Waterloo Avogadro Exam (Grade 11) and Chem 13 News Exam (Grade 12)."),
            ("Do you offer private chemistry tutoring online for Ottawa students?", "Yes. Ottawa students can take the same private 1-on-1 Chemistry coaching live online by video with a shared whiteboard, or mix online and in-person sessions."),
            ("Can you help my teen prepare for the January chemistry exam?", "Yes. We start with a free assessment to find the weakest units, then build a plan with targeted review and timed, corrected practice exams. Starting several weeks before the exam gives the most time to fix gaps."),
            ("Who teaches the chemistry sessions?", "Grade 11 and 12 Chemistry is coached by founder and lead coach Harleen Kaur, a current private high school teacher with a B.Sc. and M.Sc. and a background in pharmacy."),
        ],
        "related": [("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SCH4C", "College Chemistry", "/sch4c-college-chemistry-tutor-ottawa/"), ("Is SCH3U hard?", "Guide", "/is-sch3u-hard/"), ("January exams", "Guide", "/how-to-prepare-for-january-exams/"), ("Online Chemistry", "Ontario", "/online-chemistry-tutor-ontario/"), ("Balancing equations", "Guide", "/how-to-balance-chemical-equations/"), ("Stoichiometry", "Guide", "/how-to-do-stoichiometry/")],
    },
    {
        "slug": "online-chemistry-tutor-ontario", "kind": "hub", "online": True, "card": "Online Chemistry tutoring",
        "title": "Online Chemistry Tutor (Ontario Curriculum): SCH3U, SCH4U, SCH4C | QueensCoaching",
        "desc": "Live 1-on-1 online Chemistry tutoring for the Ontario curriculum: SCH3U, SCH4U and SCH4C, including students taking Chemistry through an online or summer school. Book a free assessment.",
        "h1": "Online Chemistry tutor for the Ontario curriculum",
        "sub": "Live 1-on-1 SCH3U, SCH4U and SCH4C coaching by video, for students anywhere in Ontario, Canada or abroad, including students taking Chemistry through an online school.",
        "answer": "QueensCoaching offers live 1-on-1 online Chemistry tutoring that follows the Ontario curriculum for SCH3U, SCH4U and SCH4C. Sessions use video with a shared whiteboard, notes are sent digitally, and every student starts with a free assessment.",
        "sections": [
            ("How online sessions work", """<ul><li><strong>Live 1-on-1 video</strong> with a shared whiteboard, so students can write and solve together with the coach</li>
<li><strong>Personalized digital notes</strong> for every unit, and stationery shipped within Canada</li>
<li><strong>Practice tests</strong> before every school test and the final exam</li>
<li><strong>Your time zone.</strong> Sessions are scheduled around school and activities</li></ul>"""),
            ("Taking SCH4U or SCH3U through an online school?", """<p>Many students take Chemistry through an online or summer school, often in a shorter time frame with less live teaching. We tutor alongside any Ontario SCH3U, SCH4U or SCH4C course, following the same curriculum. QueensCoaching is a tutoring service, so we do not grant credits: the credit always comes from the student's school.</p>"""),
            ("Courses we coach online", """<div class="pills"><a class="pill" href="/sch3u-chemistry-tutor-ottawa/"><strong>SCH3U</strong> Grade 11 Chemistry</a><a class="pill" href="/sch4u-chemistry-tutor-ottawa/"><strong>SCH4U</strong> Grade 12 Chemistry</a><a class="pill" href="/sch4c-college-chemistry-tutor-ottawa/"><strong>SCH4C</strong> College Chemistry</a><span class="pill">AP, IB &amp; GCSE Chemistry</span></div>
<p>Live in Ottawa? We also coach in person: see <a href="/chemistry-tutor-ottawa/">Chemistry tutor in Ottawa</a>.</p>"""),
        ],
        "faq": [
            ("Can you help with an online SCH4U credit course?", "Yes. We tutor students taking SCH4U through online and summer schools, following the Ontario curriculum. We do not grant credits; the credit comes from the student's school."),
            ("Is online tutoring as effective as in person?", "For many students it works very well, because sessions are live, 1-on-1 and use a shared whiteboard. The free assessment helps decide which format suits your child."),
            ("Do you tutor students outside Ontario?", "Yes. We coach students across Canada and abroad, including AP, IB and GCSE Chemistry, in their time zone."),
            ("How much does online Chemistry tutoring cost?", "Every student's needs are different, so we share pricing after the free assessment, along with a written plan."),
        ],
        "related": [("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SCH4C", "College Chemistry", "/sch4c-college-chemistry-tutor-ottawa/"), ("Chemistry", "Tutor in Ottawa", "/chemistry-tutor-ottawa/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/"), ("Online & summer SCH4U", "Guide", "/sch4u-online-course-help/"), ("Online Biology", "Ontario curriculum", "/online-biology-tutor-ontario/")],
    },
    {
        "slug": "physics-tutor-ottawa", "kind": "hub", "card": "Grade 11 & 12 Physics", "eyebrow": "1-on-1 Physics tutoring", "service": "Physics tutoring",
        "title": "Physics Tutor in Ottawa: Grade 11 & 12 (SPH3U, SPH4U) | QueensCoaching",
        "desc": "1-on-1 Grade 11 and 12 Physics tutoring in Ottawa and online: SPH3U, SPH4U and SPH4C. We rebuild the math behind every formula. Personalized notes and stationery included. Book a free assessment.",
        "h1": "Physics tutor in Ottawa for Grade 11 &amp; 12",
        "sub": "Personalized 1-on-1 SPH3U, SPH4U and SPH4C coaching, in person across Ottawa or live online. We fix the basics while we cover the curriculum.",
        "answer": "QueensCoaching offers 1-on-1 Grade 11 and 12 Physics tutoring in Ottawa and online, following the Ontario curriculum unit by unit. Most physics marks are lost on the math behind the formulas, so every student starts with a free assessment that checks those skills, then gets a written plan within 24 hours.",
        "sections": [
            ("Physics courses we coach", """<div class="grid" style="margin-top:8px">
<article class="card card-feature"><span class="tag">SPH3U</span><h3>Grade 11 Physics</h3><p>Kinematics, forces, energy, waves and sound, electricity and magnetism.</p><a class="card-link" href="/sph3u-physics-tutor-ottawa/">View SPH3U →</a></article>
<article class="card card-feature"><span class="tag">SPH4U</span><h3>Grade 12 Physics</h3><p>Dynamics, energy and momentum, fields, the wave nature of light, modern physics.</p><a class="card-link" href="/sph4u-physics-tutor-ottawa/">View SPH4U →</a></article>
<article class="card"><span class="tag">SPH4C</span><h3>Grade 12 College Physics</h3><p>Practical physics for college technology and trades pathways.</p><a class="card-link" href="/book/">Ask about SPH4C →</a></article>
</div>"""),
            ("How we coach Physics", """<p>Physics is where math meets the real world. Students who struggle usually understand the idea but get stuck on the algebra, trigonometry or vectors needed to solve the problem. We coach both at once:</p>
<ul><li>A starting check of the Grade 10 Math and Science skills physics depends on</li>
<li>Step-by-step problem solving: draw it, list what you know, pick the formula, solve, check the units</li>
<li>Free-body diagrams and vector practice until they feel natural</li>
<li>Personalized notes for every unit, kept in a binder, with all stationery included</li>
<li>Practice tests before every school test and the final exam, plus lab report help</li>
<li>True 1-on-1 attention every session, and a monthly progress note for parents</li></ul>"""),
            ("Why Physics feels hard", """<p>Physics asks students to read a situation, decide which idea applies, and then do the math. If rearranging formulas, trig ratios or exponent laws are shaky, even a well-understood idea turns into a wrong answer. Our <a href="/exponent-laws-guide/">exponent laws guide</a> and <a href="/is-mhf4u-hard/">Is MHF4U hard?</a> cover math skills that show up in SPH4U. Taking Advanced Functions alongside SPH4U helps, and we fill math gaps as we go.</p>"""),
            ("In person across Ottawa, or online", """<p>We coach Physics students in person in <a href="/tutor-kanata-ottawa/">Kanata</a>, <a href="/tutor-barrhaven-ottawa/">Barrhaven</a>, <a href="/tutor-orleans-ottawa/">Orléans</a>, <a href="/tutor-nepean-ottawa/">Nepean</a> and <a href="/tutor-stittsville-ottawa/">Stittsville</a>, and live online with a shared whiteboard anywhere in Ontario or abroad. See <a href="/areas/">all areas</a>.</p>"""),
            ("What parents can do", """<ul><li>Ask your teen to talk you through one homework problem. Where they get stuck shows whether the gap is the physics idea or the math.</li>
<li>Check whether your teen's university plans need SPH4U. Many engineering and physical science programs do. See <a href="/grade-12-courses-for-university-ontario/">Which Grade 12 courses do I need?</a></li>
<li>Get help early, ideally before the Forces unit in SPH3U or the Dynamics unit in SPH4U.</li>
<li>Book a free assessment. We check the math and science foundations and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Which Physics courses do you tutor?", "Grade 11 SPH3U, Grade 12 SPH4U and Grade 12 College SPH4C, plus Grade 9 and 10 Science. We also coach AP and IB Physics online."),
            ("Is tutoring 1-on-1?", "Yes. Every session is one coach and one student, in person in Ottawa or live online."),
            ("How much does Physics tutoring cost?", "Every student's needs are different, so we share pricing after the free assessment, along with a written plan."),
            ("Can you help with the Waterloo physics contest?", "Yes. We offer optional practice for the University of Waterloo Sir Isaac Newton (SIN) Exam for senior physics students."),
        ],
        "related": [("SPH3U", "Grade 11 Physics", "/sph3u-physics-tutor-ottawa/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("Is SPH4U hard?", "Guide", "/is-sph4u-hard/"), ("Online Physics", "Ontario curriculum", "/online-physics-tutor-ontario/")],
    },
    {
        "slug": "math-tutor-ottawa", "kind": "hub", "card": "Grade 9–12 Math", "eyebrow": "1-on-1 Math tutoring", "service": "Math tutoring",
        "title": "Math Tutor in Ottawa: Grade 9–12 (MTH1W to MCV4U) | QueensCoaching",
        "desc": "1-on-1 Grade 9–12 Math tutoring in Ottawa and online: MTH1W and EQAO, MPM2D, MCR3U, MHF4U and MCV4U. We fix the basics while we cover the curriculum. Notes and stationery included. Book a free assessment.",
        "h1": "Math tutor in Ottawa for Grade 9–12",
        "sub": "Personalized 1-on-1 high school math coaching, from Grade 9 MTH1W to Grade 12 Calculus, in person across Ottawa or live online. We fix the basics while we cover the curriculum.",
        "answer": "QueensCoaching offers 1-on-1 Grade 9–12 Math tutoring in Ottawa and online, following the Ontario curriculum course by course. Every student starts with a free assessment that finds the earlier skills holding them back, then gets a written plan within 24 hours, personalized notes and all stationery.",
        "sections": [
            ("Math courses we coach", """<div class="grid" style="margin-top:8px">
<article class="card"><span class="tag">MTH1W</span><h3>Grade 9 Math</h3><p>The de-streamed Grade 9 course, with EQAO prep.</p><a class="card-link" href="/mth1w-grade-9-math-tutor-ottawa/">View MTH1W →</a></article>
<article class="card"><span class="tag">MPM2D</span><h3>Grade 10 Math</h3><p>Quadratics, analytic geometry and trigonometry.</p><a class="card-link" href="/mpm2d-math-tutor-ottawa/">View MPM2D →</a></article>
<article class="card"><span class="tag">MCR3U</span><h3>Grade 11 Functions</h3><p>Functions, exponential, discrete and trig functions.</p><a class="card-link" href="/mcr3u-functions-tutor-ottawa/">View MCR3U →</a></article>
<article class="card card-feature"><span class="tag">MHF4U</span><h3>Advanced Functions</h3><p>Logarithms, trig, polynomial and rational functions.</p><a class="card-link" href="/mhf4u-advanced-functions-tutor-ottawa/">View MHF4U →</a></article>
<article class="card card-feature"><span class="tag">MCV4U</span><h3>Calculus &amp; Vectors</h3><p>Derivatives, optimization, vectors, lines and planes.</p><a class="card-link" href="/mcv4u-calculus-vectors-tutor-ottawa/">View MCV4U →</a></article>
</div>
<p>We also coach <a href="/mfm2p-grade-10-applied-math-tutor-ottawa/">MFM2P</a> (Grade 10 applied), <a href="/mbf3c-college-math-tutor-ottawa/">MBF3C</a> (Grade 11 college), <a href="/mdm4u-data-management-tutor-ottawa/">MDM4U</a> (Data Management) and <a href="/map4c-college-math-tutor-ottawa/">MAP4C</a> (Grade 12 college). <a href="/courses/#math">See all Math courses</a>.</p>"""),
            ("How we coach Math", """<p>High school math is a ladder: each course stands on the one before. A student struggling in Grade 11 Functions is often missing a Grade 9 or 10 skill, like integers, exponent laws or factoring. We fix the basics while we cover the curriculum:</p>
<ul><li>A free assessment with a foundations check, shared with parents</li>
<li>A written plan within 24 hours: the gaps to close and the course to cover</li>
<li>Personalized notes for every unit, kept in a binder, with all stationery included</li>
<li>Practice tests before every unit test and the final exam</li>
<li>True 1-on-1 attention every session, and a monthly progress note for parents</li></ul>"""),
            ("Where students usually get stuck", """<div class="table-wrap"><table class="compare"><thead><tr><th>Course</th><th>Common sticking point</th><th>Earlier skill behind it</th></tr></thead><tbody>
<tr><td>MTH1W</td><td>Algebra and linear relations</td><td>Fractions, integers, order of operations</td></tr>
<tr><td>MPM2D</td><td>Factoring and quadratics</td><td>Exponent laws, expanding expressions</td></tr>
<tr><td>MCR3U</td><td>Transformations, exponential functions, trig</td><td>Factoring, exponent laws, Grade 10 trig</td></tr>
<tr><td>MHF4U</td><td>Logarithms, rational functions, trig identities</td><td>MCR3U functions and trig</td></tr>
<tr><td>MCV4U</td><td>Derivative rules, optimization, vectors</td><td>Algebra, exponents and trig from MHF4U</td></tr>
</tbody></table></div>
<p>Read more in our guides: <a href="/exponent-laws-guide/">Exponent laws explained</a>, <a href="/is-mhf4u-hard/">Is MHF4U hard?</a> and <a href="/is-mcv4u-hard/">Is MCV4U hard?</a></p>"""),
            ("In person across Ottawa, or online", """<p>We coach Math students in person in <a href="/tutor-kanata-ottawa/">Kanata</a>, <a href="/tutor-barrhaven-ottawa/">Barrhaven</a>, <a href="/tutor-orleans-ottawa/">Orléans</a>, <a href="/tutor-nepean-ottawa/">Nepean</a> and <a href="/tutor-stittsville-ottawa/">Stittsville</a>, and live online with a shared whiteboard anywhere in Ontario or abroad. See <a href="/areas/">all areas</a>.</p>"""),
            ("What parents can do", """<ul><li>Look at the last few tests together and note which kinds of questions lost marks. That usually points to the gap.</li>
<li>Encourage short, regular practice instead of cramming the night before.</li>
<li>Check the math your teen's university or college plans need. See <a href="/grade-12-courses-for-university-ontario/">Which Grade 12 courses do I need?</a></li>
<li>Book a free assessment. We find the gaps and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Which Math courses do you tutor?", "Every Ontario Grade 9–12 math course, from MTH1W and EQAO prep to MPM2D, MCR3U, MHF4U and MCV4U, plus MFM2P, MBF3C, MDM4U and MAP4C. We also coach SAT, AP and IB math online."),
            ("Is tutoring 1-on-1?", "Yes. Every session is one coach and one student, in person in Ottawa or live online."),
            ("How much does Math tutoring cost?", "Every student's needs are different, so we share pricing after the free assessment, along with a written plan."),
            ("Can you help with Waterloo math contests?", "Yes. We offer optional practice for University of Waterloo math contests such as the Euclid Contest for Grade 12 students."),
        ],
        "related": [("MTH1W", "Grade 9 Math", "/mth1w-grade-9-math-tutor-ottawa/"), ("MPM2D", "Grade 10 Math", "/mpm2d-math-tutor-ottawa/"), ("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("Online Math", "Ontario curriculum", "/online-math-tutor-ontario/"), ("Physics", "Tutor in Ottawa", "/physics-tutor-ottawa/"), ("MPM2D vs MFM2P", "Guide", "/mpm2d-vs-mfm2p/")],
    },
    {
        "slug": "online-tutoring-ontario", "kind": "hub", "online": True, "card": "Online across Ontario",
        "eyebrow": "Live 1-on-1 online tutoring", "service": "Online tutoring", "crumb": ("Areas", "/areas/"), "active": "Areas",
        "title": "Online Tutoring in Ontario: Grade 9–12 Math & Science by Course Code | QueensCoaching",
        "desc": "Live 1-on-1 online tutoring for Ontario Grade 9–12 Math, Chemistry, Biology and Physics, taught by course code: MHF4U, MCV4U, SCH4U, SPH4U, SBI4U and more. For day school, online and summer school students. Book a free assessment.",
        "h1": "Online tutoring in Ontario: Grade 9–12 Math &amp; Science",
        "sub": "Live 1-on-1 coaching by video, matched to your child's exact Ontario course code, wherever you live in the province. In-person coaching is also available in Ottawa.",
        "answer": "QueensCoaching offers live 1-on-1 online tutoring for Ontario Grade 9–12 Math and Science, taught by course code so every session matches what your child is learning at school. Sessions run by video with a shared whiteboard. Every student starts with a free assessment and gets a written plan within 24 hours.",
        "sections": [
            ("Who online tutoring is for", """<p>Online coaching works for any Ontario high school student with a laptop or tablet, but most of the families who contact us fit one of these situations:</p>
<ul><li><strong>Grade 11 and 12 students heading to university</strong>, in the courses that programs ask for most: <a href="/mhf4u-advanced-functions-tutor-ottawa/">MHF4U</a>, <a href="/mcv4u-calculus-vectors-tutor-ottawa/">MCV4U</a>, <a href="/sch4u-chemistry-tutor-ottawa/">SCH4U</a>, <a href="/sph4u-physics-tutor-ottawa/">SPH4U</a> and <a href="/sbi4u-biology-tutor-ottawa/">SBI4U</a>.</li>
<li><strong>Students taking a credit through an online or summer school</strong>, who have the course material but less live teaching.</li>
<li><strong>IB and AP students</strong> who need help with both the Ontario course and the extra depth of their program.</li>
<li><strong>Families anywhere in Ontario</strong>, from the GTA and Hamilton to London, Kingston and the north, plus Ontario students living abroad.</li></ul>
<p>Every session is online and 1-on-1: one coach, one student, on a live video call. We do not run offices outside Ottawa.</p>"""),
            ("How a live online session works", """<ol><li><strong>Before the session</strong>, your teen shares what is coming up: the unit, a homework set, or the date of the next test.</li>
<li><strong>During the session</strong>, we work on a shared whiteboard. Your teen writes the steps, and the coach can see each line as it happens, so small errors are caught early instead of on the test.</li>
<li><strong>Gaps get fixed on the spot.</strong> If a Grade 12 question breaks down because of a Grade 10 skill, such as factoring or balancing equations, we stop and rebuild that skill. We fix the basics while we cover the curriculum.</li>
<li><strong>After the session</strong>, personalized digital notes and practice questions are sent, so there is a clear record of what was covered. Stationery is shipped within Canada.</li>
<li><strong>Parents stay informed</strong> with a monthly progress note.</li></ol>"""),
            ("Every Ontario course we coach online", """<p>We teach by Ontario course code, so sessions follow the same expectations as your teen's school, whether that is a public, Catholic, private, online or summer school. Each course page lists the units and the earlier skills we check:</p>
{{ONLINE_COURSES}}
<p style="margin-top:16px">We also coach MCF3M, SPH4C and SNC2P online, plus <a href="/ib-tutor-online-ontario/">IB</a>, <a href="/ap-tutor-online/">AP</a> and SAT Math and Science.</p>"""),
            ("Online tutoring by subject and city", """<p>These pages go deeper into each subject, or answer questions families in a particular city ask us:</p>
{{ONLINE_HUBS}}"""),
            ("Why online works well for Grade 11 and 12", """<p>Grade 11 and 12 is when marks start to count for university applications, and it is also when timetables are busiest. Online coaching helps in practical ways:</p>
<ul><li><strong>No travel time.</strong> A session can fit between practice and dinner, which makes a steady weekly routine easier to keep.</li>
<li><strong>Shorter, more frequent sessions</strong> are possible before a big unit test or the final exam.</li>
<li><strong>Everything is written down.</strong> Digital notes and whiteboard work make it easy to review before the exam.</li>
<li><strong>The right course, not just the right subject.</strong> Many students cannot find a local tutor who knows MCV4U vectors or SCH4U equilibrium in detail. Online, location does not limit that choice.</li></ul>
<p>Not sure which Grade 12 courses your teen needs? See <a href="/grade-12-courses-for-university-ontario/">Which Grade 12 courses do I need for university?</a> and <a href="/top-6-average-ontario-university/">How the top 6 average works</a>.</p>"""),
            ("Taking a course online or in summer school?", """<p>Many Ontario students take a credit through an online or summer school to free up their timetable, take a course their school does not offer, or improve a mark. These courses follow the same curriculum, often in less time and with less live teaching. We tutor alongside them. QueensCoaching is a tutoring service and does not grant credits: the credit always comes from the student's school. Our guides explain how to keep up with online <a href="/mhf4u-online-course-help/">MHF4U</a>, <a href="/mcv4u-online-course-help/">MCV4U</a> and <a href="/sch4u-online-course-help/">SCH4U</a>.</p>"""),
            ("Live in Ottawa?", """<p>Families in Ottawa can choose online sessions or in-person coaching. See <a href="/areas/">the Ottawa areas we serve</a>, including <a href="/tutor-kanata-ottawa/">Kanata</a>, <a href="/tutor-barrhaven-ottawa/">Barrhaven</a> and <a href="/tutor-orleans-ottawa/">Orléans</a>.</p>"""),
            ("What parents can do", """<ul><li>Set up a quiet spot with a laptop or tablet, a camera and a reliable connection. A stylus or writing tablet makes the whiteboard easier, but it is not required.</li>
<li>Share the course outline or the school's unit schedule, so sessions can plan ahead of each test.</li>
<li>Read our guide <a href="/how-to-choose-a-tutor/">How to choose a tutor</a> for the questions worth asking any tutor, including us.</li>
<li>Book a free assessment. We check the foundations your teen's course depends on and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Do you tutor students anywhere in Ontario?", "Yes. Online sessions are available to students anywhere in Ontario, across Canada and abroad. In-person coaching is available in Ottawa only."),
            ("What does my teen need for online sessions?", "A laptop or tablet with a camera and microphone, and a reliable internet connection. A stylus or writing tablet helps with the shared whiteboard but is not required."),
            ("Can sessions follow my child's school schedule and tests?", "Yes. We teach by Ontario course code and plan around your teen's own unit tests, assignments and final exam dates."),
            ("How much does online tutoring cost?", "Every student's needs are different, so we share pricing after the free assessment, along with a written plan."),
        ],
        "related": [("Online Math", "Ontario curriculum", "/online-math-tutor-ontario/"), ("Online Chemistry", "Ontario curriculum", "/online-chemistry-tutor-ontario/"), ("Online Physics", "Ontario curriculum", "/online-physics-tutor-ontario/"), ("Top 6 average", "Guide", "/top-6-average-ontario-university/"), ("Areas", "Ottawa in person", "/areas/"), ("Online Biology", "Ontario curriculum", "/online-biology-tutor-ontario/"), ("Summer & online credits", "Guide", "/summer-school-online-credits-university-admission/")],
    },
    {
        "slug": "online-math-tutor-ontario", "kind": "hub", "online": True, "card": "Online Math tutoring",
        "eyebrow": "Live 1-on-1 online Math tutoring", "service": "Math tutoring",
        "title": "Online Math Tutor (Ontario Curriculum): MHF4U, MCV4U, MCR3U & More | QueensCoaching",
        "desc": "Live 1-on-1 online Math tutoring for the Ontario curriculum, Grade 9 to 12: MTH1W, MPM2D, MFM2P, MCR3U, MHF4U, MCV4U and MDM4U, including online and summer school courses. Book a free assessment.",
        "h1": "Online Math tutor for the Ontario curriculum",
        "sub": "Live 1-on-1 Grade 9–12 Math coaching by video, from MTH1W to Calculus and Vectors, for students anywhere in Ontario, including students taking math through an online or summer school.",
        "answer": "QueensCoaching offers live 1-on-1 online Math tutoring that follows the Ontario curriculum course by course, from Grade 9 MTH1W to Grade 12 MHF4U, MCV4U and MDM4U. Students work every step on a shared whiteboard, so the coach can see exactly where a solution goes wrong, and every student starts with a free assessment.",
        "sections": [
            ("How online math sessions work", """<ul><li><strong>Every line is visible.</strong> Your teen writes each step on a shared whiteboard. In math, most lost marks come from one wrong line, such as a sign error or a factoring slip, and seeing the work live is how we find it.</li>
<li><strong>Explain, then practise.</strong> The coach models one question, your teen does the next one, and then a harder one without help.</li>
<li><strong>Personalized digital notes</strong> for every unit, with worked examples written for your teen's gaps, and stationery shipped within Canada.</li>
<li><strong>Practice tests</strong> before every unit test and the final exam, in the style your teen's teacher uses.</li></ul>"""),
            ("Which math course leads where", """<p>Ontario high school math is a ladder, and a gap on one rung shows up on the next. This table shows the usual pathway:</p>
<div class="table-wrap"><table class="compare"><thead><tr><th>Course</th><th>Usual prerequisite</th><th>Usually leads to</th></tr></thead><tbody>
<tr><td><a href="/mth1w-grade-9-math-tutor-ottawa/">MTH1W</a> Grade 9 Math</td><td>Grade 8 Math</td><td>MPM2D or MFM2P</td></tr>
<tr><td><a href="/mpm2d-math-tutor-ottawa/">MPM2D</a> Grade 10 Math (academic)</td><td>MTH1W</td><td>MCR3U or MCF3M</td></tr>
<tr><td><a href="/mfm2p-grade-10-applied-math-tutor-ottawa/">MFM2P</a> Grade 10 Math (applied)</td><td>MTH1W</td><td>MBF3C or MCF3M</td></tr>
<tr><td><a href="/mcr3u-functions-tutor-ottawa/">MCR3U</a> Grade 11 Functions</td><td>MPM2D</td><td>MHF4U and MDM4U</td></tr>
<tr><td><a href="/mhf4u-advanced-functions-tutor-ottawa/">MHF4U</a> Advanced Functions</td><td>MCR3U (or MCT4C)</td><td>MCV4U and university programs</td></tr>
<tr><td><a href="/mcv4u-calculus-vectors-tutor-ottawa/">MCV4U</a> Calculus &amp; Vectors</td><td>MHF4U, before or at the same time</td><td>Engineering, math and physical science programs</td></tr>
<tr><td><a href="/mdm4u-data-management-tutor-ottawa/">MDM4U</a> Data Management</td><td>MCR3U or MCF3M</td><td>Many business, health and social science programs</td></tr>
</tbody></table></div>
<p>Schools can make exceptions, so check with your guidance counsellor before changing pathways.</p>"""),
            ("Taking math through an online or summer school?", """<p>MHF4U, MCV4U and MDM4U are among the courses Ontario students most often take online or in summer school, usually to fit a busy Grade 12 timetable or to improve a mark. The content is the same curriculum, but there is usually less live teaching, and summer courses move much faster. Students who do well treat it like a class with fixed times, and get help as soon as a unit feels shaky. Read <a href="/mhf4u-online-course-help/">Taking MHF4U online or in summer school? How to keep up</a>.</p>
<p>QueensCoaching is a tutoring service and does not grant credits. The credit always comes from the student's school.</p>"""),
            ("A quick example of what we look for", """<p>Here is a typical MCR3U question: solve 2<sup>x+1</sup> = 32.</p>
<ol><li>Write 32 as a power of 2: 32 = 2<sup>5</sup>.</li>
<li>So 2<sup>x+1</sup> = 2<sup>5</sup>, and the exponents must be equal: x + 1 = 5.</li>
<li>x = 4. Check: 2<sup>4+1</sup> = 2<sup>5</sup> = 32. ✓</li></ol>
<p>Students who get this wrong rarely misunderstand exponential equations. Usually they do not recognize 32 as 2<sup>5</sup>, or they are unsure of the exponent laws. That is a Grade 9 or 10 skill, and it is exactly the kind of gap the free assessment finds. See our <a href="/exponent-laws-guide/">exponent laws guide</a>.</p>"""),
            ("Math courses we coach online", """<div class="pills"><a class="pill" href="/mth1w-grade-9-math-tutor-ottawa/"><strong>MTH1W</strong> Grade 9 Math</a><a class="pill" href="/mpm2d-math-tutor-ottawa/"><strong>MPM2D</strong> Grade 10 Math</a><a class="pill" href="/mfm2p-grade-10-applied-math-tutor-ottawa/"><strong>MFM2P</strong> Grade 10 Applied Math</a><a class="pill" href="/mcr3u-functions-tutor-ottawa/"><strong>MCR3U</strong> Grade 11 Functions</a><a class="pill" href="/mhf4u-advanced-functions-tutor-ottawa/"><strong>MHF4U</strong> Advanced Functions</a><a class="pill" href="/mcv4u-calculus-vectors-tutor-ottawa/"><strong>MCV4U</strong> Calculus &amp; Vectors</a><a class="pill" href="/mdm4u-data-management-tutor-ottawa/"><strong>MDM4U</strong> Data Management</a><span class="pill">MBF3C, MCF3M, MAP4C</span><span class="pill">IB, AP &amp; SAT Math</span></div>
<p>Live in Ottawa? We also coach in person: see <a href="/math-tutor-ottawa/">Math tutor in Ottawa</a>. For every subject we teach online, see <a href="/online-tutoring-ontario/">Online tutoring in Ontario</a>.</p>"""),
            ("What parents can do", """<ul><li>Ask your teen to show you their last test and point to the first line where a lost-mark question went wrong. That line usually names the gap.</li>
<li>Check that the math course on the timetable leads where your teen wants to go, using the table above and each program's admission page.</li>
<li>If a course is online or in summer school, agree on fixed weekly study times from the first day.</li>
<li>Book a free assessment. We check the earlier skills your teen's course depends on and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Can you help with an online MHF4U or MCV4U credit course?", "Yes. We tutor students taking Ontario math courses through online and summer schools, following the same curriculum. We do not grant credits; the credit comes from the student's school."),
            ("How do you see my child's work online?", "Your teen writes on a shared whiteboard during the live session, so the coach sees every step as it is written. A stylus or writing tablet helps but is not required."),
            ("Do you coach IB, AP or SAT math online?", "Yes. We coach IB Math, AP Calculus and SAT Math online, alongside the Ontario courses."),
            ("How much does online Math tutoring cost?", "Every student's needs are different, so we share pricing after the free assessment, along with a written plan."),
        ],
        "related": [("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("MDM4U", "Data Management", "/mdm4u-data-management-tutor-ottawa/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/"), ("Math", "Tutor in Ottawa", "/math-tutor-ottawa/"), ("Online & summer MCV4U", "Guide", "/mcv4u-online-course-help/"), ("MPM2D vs MFM2P", "Guide", "/mpm2d-vs-mfm2p/")],
    },
    {
        "slug": "how-to-prepare-for-january-exams", "kind": "guide", "card": "Exam preparation", "published": "2026-12-01", "updated": "2026-12-15",
        "title": "How to Prepare for January Exams: Grade 9–12 Math & Science (Ontario) | QueensCoaching",
        "desc": "A step-by-step plan to prepare for January exams in Ontario Grade 9–12 Math, Chemistry, Biology and Physics: when to start, a four-week schedule, how to study each subject, and the mistakes that cost marks.",
        "h1": "How to prepare for January exams (Grade 9–12 Math &amp; Science)",
        "sub": "A practical plan for Ontario students and parents: when to start, how to split the work over four weeks, how to study each subject, and what to avoid.",
        "answer": "Start about four weeks before the first exam, list every unit in the course, and review the weakest units first in short daily sessions that end with practice questions, not rereading. Finish with at least one full practice exam under time. Exam dates and formats vary by school board and school, so begin by checking your teen's own schedule.",
        "sections": [
            ("When are January exams in Ontario?", """<p>There is no single date. In semestered high schools, first-semester courses usually finish in late January or early February, and the final evaluation happens then. Each school board and school sets its own schedule and format:</p>
<ul><li>Most math and science courses now have a written final exam.</li>
<li>In Grade 9 Math (MTH1W), the EQAO assessment takes the place of the written exam. See <a href="/how-to-prepare-for-eqao-grade-9-math/">how to prepare for EQAO Grade 9 Math</a>.</li>
<li>Some other courses, such as open and workplace courses, may use a different final evaluation.</li>
<li>Schools that are not semestered may not have January exams at all.</li></ul>
<p><strong>The rules changed in September 2026.</strong> Under Ontario's updated assessment policy, <a href="https://www.ontario.ca/page/growing-success-assessment-evaluation-and-reporting-ontario-schools-kindergarten-grade-12" target="_blank" rel="noopener"><em>Growing Success</em></a>, a written exam in math and science is worth 20% of the final mark in Grades 9 and 10, and 25% in Grades 11 and 12. Classroom work through the course is worth 65%. Attendance and participation make up the rest: 15% in Grades 9 and 10, and 10% in Grades 11 and 12. Excused absences do not lower the mark. Your teen's course outline has the details, so read it first.</p>"""),
            ("Step 1: Make a list of every unit", """<p>Use the course outline, the unit tests and the notes. Write every unit down, then rate each one: green (comfortable), yellow (shaky) or red (lost marks or does not understand). Add the date of the exam and any culminating task due before it.</p>
<p>Be honest with the colours. Red units are where the most marks can be gained, and they are usually the ones students want to avoid. In math and science, a red unit early in the course often explains a yellow unit later. For example, weak stoichiometry in <a href="/sch3u-chemistry-tutor-ottawa/">SCH3U</a> makes the solutions and gases units harder, and weak factoring in <a href="/mpm2d-math-tutor-ottawa/">MPM2D</a> makes quadratics harder.</p>"""),
            ("Step 2: Follow a four-week plan", """<div class="table-wrap"><table class="compare"><thead><tr><th>Week</th><th>Focus</th><th>What it looks like</th></tr></thead><tbody>
<tr><td>4 weeks out</td><td>Red units</td><td>Relearn one red unit at a time: short notes, then 10–15 practice questions. Ask the teacher about anything still unclear.</td></tr>
<tr><td>3 weeks out</td><td>Yellow units</td><td>Practise each yellow unit with old tests and textbook review questions. Keep a list of every mistake and why it happened.</td></tr>
<tr><td>2 weeks out</td><td>Mixed practice</td><td>Mix questions from all units, because the exam will. Revisit the mistake list.</td></tr>
<tr><td>Final week</td><td>Exam conditions</td><td>Write at least one full practice exam under time, mark it, and fix the gaps it shows. Sleep normally the night before.</td></tr>
</tbody></table></div>
<p>Forty-five to sixty minutes a day per exam subject is plenty for most students if the time is spent on questions. A student with three exams can rotate subjects day by day.</p>"""),
            ("Step 3: Study each subject the right way", """<ul><li><strong>Math:</strong> redo questions without looking at the solution, then check. Reading worked solutions feels productive but does not prepare you to start a question alone. Time yourself on mixed sets.</li>
<li><strong>Chemistry:</strong> make a one-page sheet of formulas and conversions, and practise multi-step calculations such as stoichiometry, concentration and gas laws until the steps are automatic. Write units on every number.</li>
<li><strong>Biology:</strong> use active recall. Close the notes and draw the process from memory, such as cellular respiration or protein synthesis, then check what was missed. Practise long-answer questions out loud.</li>
<li><strong>Physics:</strong> for every problem, draw a diagram, list the known values, choose the equation, solve, and check the units. Most physics errors come from skipping the first two steps.</li></ul>"""),
            ("Step 4: Prepare for exam day", """<ol><li>Find out what is allowed: a formula sheet, a data booklet, a specific calculator. Practise with exactly that.</li>
<li>Know the format: how many sections, how many marks, and how much is multiple choice versus full solutions.</li>
<li>Plan your time: a quick look at the whole exam, easy marks first, then the long questions.</li>
<li>Show your work. In Ontario courses, partial marks for correct steps can add up even when the final answer is wrong.</li>
<li>Leave five minutes to check units, signs and whether each answer is reasonable.</li></ol>"""),
            ("Common mistakes that cost marks", """<ul><li><strong>Rereading notes instead of doing questions.</strong> It feels like studying, but exams test whether you can do the question.</li>
<li><strong>Only reviewing favourite units.</strong> The red units are where the marks are.</li>
<li><strong>Starting a few days before.</strong> A semester of math or science does not fit into one weekend.</li>
<li><strong>Late-night cramming.</strong> Sleep is when memory consolidates. Tired students make more careless errors.</li>
<li><strong>Ignoring the exam format.</strong> Students who have never practised under time often run out of it.</li></ul>"""),
            ("What parents can do", """<ul><li>Ask for the exam schedule and the course outlines early in December, and put the dates on the family calendar.</li>
<li>Help your teen do the green, yellow and red rating, then look at the plan together once a week. You do not need to know the content to ask "Which unit did you practise today?"</li>
<li>Protect sleep and a regular routine in exam weeks.</li>
<li>If a red unit is from earlier grades, such as fractions, algebra or the mole, get help early. That is exactly what we fix: we find the gap and close it while reviewing the course.</li>
<li>See our <a href="/exam-prep/">exam prep page</a>, or book a free assessment for a written exam plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("How much is the January exam worth?", "Since September 2026, a written final exam in Ontario math and science courses is worth 20% of the final mark in Grades 9 and 10, and 25% in Grades 11 and 12. In Grade 9 Math, the EQAO assessment counts for that 20%. Check the course outline for details."),
            ("My teen's school has no January exams. Do they still need to review?", "Usually yes. Most courses still have a final assessment or culminating task, and the next course in the sequence builds on this one, so reviewing weak units pays off either way."),
            ("How early should we start preparing?", "About four weeks before the first exam works for most students. If several units are weak, start earlier, ideally right after the winter break begins or before."),
            ("Can you help with just exam preparation?", "Yes. Many students come to us for exam preparation only. We start with a free assessment to find the weak units, then build a review plan around the exam date."),
        ],
        "related": [("Exam Prep", "January & June", "/exam-prep/"), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("MTH1W", "Grade 9 Math", "/mth1w-grade-9-math-tutor-ottawa/"), ("Is SPH4U hard?", "Guide", "/is-sph4u-hard/"), ("EQAO Grade 9 Math", "Guide", "/how-to-prepare-for-eqao-grade-9-math/")],
    },
    {
        "slug": "mhf4u-online-course-help", "kind": "guide", "card": "Online & summer MHF4U", "published": "2026-12-01",
        "title": "Taking MHF4U Online or in Summer School? How to Keep Up | QueensCoaching",
        "desc": "Taking Advanced Functions (MHF4U) through an online or summer school? What is different, a weekly plan that works, the MCR3U skills to refresh first, warning signs of falling behind, and how it fits university plans.",
        "h1": "Taking MHF4U online or in summer school? How to keep up",
        "sub": "A practical guide for Ontario students and parents: what changes when Advanced Functions is online or compressed into the summer, and the habits that keep students on track.",
        "answer": "Online and summer MHF4U follow the same Ontario curriculum as day school, usually with less live teaching and, in summer, far less time. The students who keep up set fixed study times, refresh their Grade 11 Functions skills in the first week, and get help as soon as a unit feels shaky instead of waiting for the final. QueensCoaching tutors alongside these courses but does not grant credits; the credit comes from the student's school.",
        "sections": [
            ("Why students take MHF4U online or in summer", """<p>Advanced Functions is one of the courses Ontario students most often take outside regular day school. Common reasons include:</p>
<ul><li><strong>Making room in Grade 12</strong> for MCV4U, which needs MHF4U before it or at the same time.</li>
<li><strong>Lightening a heavy semester</strong> that already has SCH4U, SPH4U or SBI4U.</li>
<li><strong>Fixing a timetable conflict</strong> or taking a course the home school cannot offer that semester.</li>
<li><strong>Retaking the course</strong> to strengthen understanding or improve a mark.</li></ul>
<p>Any of these can work well. The course content is the same: the four strands of exponential and logarithmic, trigonometric, polynomial and rational functions, and characteristics of functions. See the <a href="/mhf4u-advanced-functions-tutor-ottawa/">MHF4U course page</a> for the full list.</p>"""),
            ("What is different about online and summer MHF4U?", """<div class="table-wrap"><table class="compare"><thead><tr><th></th><th>Day school</th><th>Online (often self-paced)</th><th>Summer school</th></tr></thead><tbody>
<tr><td><strong>Live teaching</strong></td><td>Daily lessons</td><td>Often limited; mostly reading and videos</td><td>Daily, but compressed</td></tr>
<tr><td><strong>Pace</strong></td><td>One semester</td><td>Set by the student within the school's rules</td><td>A few weeks</td></tr>
<tr><td><strong>Main risk</strong></td><td>Falling behind on one unit</td><td>Putting it off, then rushing</td><td>No time to recover from one bad unit</td></tr>
<tr><td><strong>Final evaluation</strong></td><td>Set by the school</td><td>Set by the school; may be supervised</td><td>Set by the school</td></tr>
</tbody></table></div>
<p>Rules about deadlines, proctored tests and the final exam differ between schools, so read the course information carefully on day one.</p>"""),
            ("A weekly routine that keeps you on track", """<ol><li><strong>Fix your study times.</strong> Put MHF4U in the calendar on set days and times, as if it were a class. For a self-paced course, that is the single most important habit.</li>
<li><strong>Work in a loop:</strong> read or watch the lesson, write short notes in your own words, do the practice questions, then check them.</li>
<li><strong>Mark every question you could not start</strong> and bring the list to your teacher or tutor that week, not at the end of the unit.</li>
<li><strong>Do a weekly checkpoint.</strong> Ten mixed questions from all lessons so far, without notes.</li>
<li><strong>Stay ahead of the deadlines.</strong> Aim to finish each unit a few days before the school's due date, so one hard week does not become a crisis.</li></ol>"""),
            ("The MCR3U skills to refresh first", """<p>MHF4U assumes Grade 11 Functions is solid, and in a short or self-paced course there is little time to review. Spend the first week on these:</p>
<ul><li><strong>Factoring</strong>, including common factors, trinomials and difference of squares. Polynomial and rational functions depend on it.</li>
<li><strong>Exponent laws.</strong> Logarithms are built on them. See our <a href="/exponent-laws-guide/">exponent laws guide</a>.</li>
<li><strong>Transformations</strong> of functions: stretches, reflections and shifts. Every MHF4U graph uses them.</li>
<li><strong>Trigonometry</strong>: special triangles, the CAST rule and sinusoidal graphs. These lead directly to radians and trig identities.</li></ul>
<p>A quick self-check: can your teen solve 2<sup>x+1</sup> = 32 (answer: x = 4) and factor x<sup>2</sup> − 5x + 6 = (x − 2)(x − 3) without help? If not, start there.</p>"""),
            ("Signs you are falling behind", """<ul><li>More than a week without logging in to a self-paced course</li>
<li>Skipping practice questions and going straight to the next lesson</li>
<li>Unit tests feel like guesswork, even after reviewing the notes</li>
<li>The logarithms or trig identities unit is taking twice as long as planned</li>
<li>Stress building as the end date gets close</li></ul>
<p>Each of these is easier to fix in week two than in the final week.</p>"""),
            ("Does an online or summer MHF4U affect university plans?", """<p>For most students, the credit counts like any other Grade 12 U course and can be part of the <a href="/top-6-average-ontario-university/">top 6 average</a>. Some programs and universities have their own rules about when and how prerequisite courses are taken, or about repeated courses. Check each program on ouinfo.ca and the university's own admission page, and confirm with your guidance counsellor before choosing the online or summer route. See also <a href="/grade-12-courses-for-university-ontario/">Which Grade 12 courses do I need for university?</a></p>"""),
            ("What parents can do", """<ul><li>Ask to see the course calendar or deadlines in the first week, and agree on fixed study times together.</li>
<li>Check progress once a week: how many lessons are done, and what was hard.</li>
<li>Watch for avoidance. A teen who stops talking about the course is often stuck.</li>
<li>Line up help early. We tutor alongside online and summer MHF4U, follow the same curriculum, and send a written plan within 24 hours of a free assessment.</li></ul>"""),
        ],
        "faq": [
            ("Is online MHF4U harder than taking it in class?", "The content is the same. Many students find online harder to manage because there is less live teaching and more self-discipline needed. With a fixed routine and help when stuck, it works well."),
            ("How long does summer school MHF4U take?", "It depends on the school, but summer courses are much shorter than a semester, usually a matter of weeks. Check the dates and daily hours with the school offering it."),
            ("Can you help if my child's MHF4U course is self-paced?", "Yes. We help students set a schedule, teach the lessons they find hard, and review before each test, following the Ontario curriculum."),
            ("Does QueensCoaching give the MHF4U credit?", "No. QueensCoaching is a tutoring service. The credit always comes from the student's school, whether that is a day school, online school or summer school."),
        ],
        "related": [("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("Is MHF4U hard?", "Guide", "/is-mhf4u-hard/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("Online Math", "Ontario curriculum", "/online-math-tutor-ontario/"), ("Top 6 average", "Guide", "/top-6-average-ontario-university/"), ("Online & summer MCV4U", "Guide", "/mcv4u-online-course-help/"), ("Summer & online credits", "Guide", "/summer-school-online-credits-university-admission/")],
    },
    {
        "slug": "top-6-average-ontario-university", "kind": "guide", "card": "University admission", "published": "2026-12-01",
        "title": "How the Top 6 Average Works for Ontario University Admission | QueensCoaching",
        "desc": "How Ontario universities calculate a top 6 admission average from Grade 12 U and M courses, why required courses always count, a worked example, how repeated and summer courses may be treated, and where to check official requirements.",
        "h1": "How the top 6 average works for Ontario university admission",
        "sub": "A plain-English guide for Ontario families: which courses count, why the required ones matter most, a worked example, and where to confirm the details for each program.",
        "answer": "Most Ontario universities calculate an admission average from a student's six best Grade 12 University (U) or University/College (M) courses, and the courses a program requires must be part of those six. Details differ by university and program, such as how repeated, summer or online courses are treated. Always confirm on ouinfo.ca, each university's admission page and with your guidance counsellor.",
        "sections": [
            ("What is the top 6 average?", """<p>When a student applies to an Ontario university through the Ontario Universities' Application Centre (OUAC), the university looks at their Grade 12 courses. Most programs build an admission average from six Grade 12 courses:</p>
<ul><li><strong>The required courses</strong> for that program, such as ENG4U plus MHF4U and MCV4U for engineering. These always count, even if they are not the student's highest marks.</li>
<li><strong>The best remaining 4U or 4M courses</strong> to make six in total.</li></ul>
<p>Grade 12 College (C) and Workplace (E) courses usually do not count toward a university average. Because every program has different required courses, the same student can have a different average for each program they apply to.</p>"""),
            ("A worked example", """<p>Here is an example with made-up marks, to show how the calculation works. It is not a real admission range.</p>
<div class="table-wrap"><table class="compare"><thead><tr><th>Course</th><th>Mark</th></tr></thead><tbody>
<tr><td>ENG4U English</td><td>84</td></tr><tr><td>MHF4U Advanced Functions</td><td>88</td></tr><tr><td>MCV4U Calculus &amp; Vectors</td><td>79</td></tr>
<tr><td>SCH4U Chemistry</td><td>82</td></tr><tr><td>SPH4U Physics</td><td>86</td></tr><tr><td>SBI4U Biology</td><td>90</td></tr>
<tr><td>MDM4U Data Management</td><td>93</td></tr><tr><td>A 4U history elective</td><td>91</td></tr>
</tbody></table></div>
<p><strong>For a program requiring ENG4U, MHF4U, MCV4U, SCH4U and SPH4U</strong> (typical of engineering): the five required courses add to 84 + 88 + 79 + 82 + 86 = 419. The best remaining course is MDM4U at 93. Total 512 ÷ 6 = <strong>85.3</strong>.</p>
<p><strong>For a program requiring only ENG4U and MHF4U:</strong> 84 + 88 = 172, plus the best four others, 93 + 91 + 90 + 86 = 360. Total 532 ÷ 6 = <strong>88.7</strong>.</p>
<p>Same student, same marks, a difference of more than three points. The 79 in MCV4U is the reason: a required course counts even when it is the lowest mark. This is why the required courses deserve the most attention.</p>"""),
            ("When do universities look at marks?", """<p>Ontario universities often make early offers using Grade 11 final marks and whatever Grade 12 marks are available, such as first-semester finals or midterm marks, then confirm offers once final Grade 12 marks arrive. Offers usually depend on keeping marks up through the end of the year. Each university explains its own timing on its admission pages.</p>"""),
            ("Repeated, summer and online courses", """<p>Policies differ. Some universities use the highest mark when a course is repeated; others may consider the first attempt, or look more closely for competitive programs. Some programs pay attention to when and where a required course was taken. A course taken in summer or online usually counts like any other 4U or 4M credit, but if your teen plans to take a required course that way, check each program's rules first and talk with the guidance counsellor. Our guide <a href="/mhf4u-online-course-help/">Taking MHF4U online or in summer school?</a> covers the practical side.</p>"""),
            ("Is the average the only thing that matters?", """<p>For many programs, the average and the required courses are the main factors. Some competitive programs also ask for a supplementary application, essays, interviews or portfolios, or weigh specific courses more heavily. A few programs calculate their average differently. ouinfo.ca lists each program's requirements and typical admission ranges, and the university's own page has the final word.</p>"""),
            ("How students can strengthen their top 6", """<ul><li><strong>Protect the required courses.</strong> They cannot be dropped from the average, so they are where extra help pays off most. See <a href="/is-mcv4u-hard/">Is MCV4U hard?</a> and <a href="/is-sph4u-hard/">Is SPH4U hard?</a></li>
<li><strong>Take one or two extra 4U or 4M courses</strong> in subjects where your teen is strong, so the best-remaining slots have good options.</li>
<li><strong>Spread the hardest courses</strong> across both semesters where the timetable allows.</li>
<li><strong>Fix gaps in Grade 11</strong>, before the Grade 12 marks that count. Most Grade 12 struggles start with a Grade 11 skill.</li></ul>"""),
            ("What parents can do", """<ul><li>Make a short list of programs and look up the required courses for each on <a href="https://www.ouinfo.ca/" target="_blank" rel="noopener">ouinfo.ca</a>.</li>
<li>Check application dates and steps on the <a href="https://www.ouac.on.ca/" target="_blank" rel="noopener">OUAC website</a>.</li>
<li>Read each university's own admission page, since it is the official source for its rules.</li>
<li>Talk with the guidance counsellor before changing courses or adding summer or online credits.</li>
<li>Book a free assessment if a required math or science course is at risk. We find the gaps and send a written plan within 24 hours.</li></ul>
<p>See also: <a href="/grade-12-courses-for-university-ontario/">Which Grade 12 courses do I need for university?</a></p>"""),
        ],
        "faq": [
            ("Is ENG4U always part of the top 6?", "Almost every Ontario university program requires ENG4U, so it is usually one of the six courses. Check each program's requirements to be sure."),
            ("Do Grade 12 College (4C) courses count toward the top 6?", "Universities generally use Grade 12 U and M courses for the admission average. C courses usually do not count, though they may still appear on the transcript. Confirm with each university."),
            ("What average do I need to get in?", "It depends on the program and changes from year to year. ouinfo.ca lists typical admission ranges for each program, and each university's site has the details. We do not publish cut-offs because they change."),
            ("Can tutoring help raise my child's average?", "Results vary by learner, but help in a required course often makes the biggest difference, because that mark always counts. We start with a free assessment and a written plan."),
        ],
        "related": [("Grade 12 courses", "Guide", "/grade-12-courses-for-university-ontario/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("MDM4U", "Data Management", "/mdm4u-data-management-tutor-ottawa/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/"), ("Summer & online credits", "Guide", "/summer-school-online-credits-university-admission/")],
    },
    {
        "slug": "online-tutor-oakville", "kind": "hub", "online": True, "card": "Oakville students, online",
        "eyebrow": "Online tutoring for Oakville students", "service": "Math and science tutoring", "crumb": ("Areas", "/areas/"), "active": "Areas",
        "title": "Online Math & Science Tutor for Oakville Students: Grade 9–12, IB & AP | QueensCoaching",
        "desc": "Live 1-on-1 online Math, Chemistry, Physics and Biology tutoring for Oakville high school students: MHF4U, MCV4U, SCH4U, SPH4U, SBI4U, IB and AP. Online only, by video. Book a free assessment.",
        "h1": "Online Math &amp; Science tutor for Oakville students",
        "sub": "Live 1-on-1 Grade 9–12 coaching by video for Oakville families, with a focus on Grade 12 university courses, IB and AP. Sessions are online only.",
        "answer": "QueensCoaching tutors Oakville high school students online, live and 1-on-1 by video with a shared whiteboard. We teach by Ontario course code, so sessions match what your teen is learning in a Halton school, and we also coach IB and AP Math and Science. We do not offer in-person sessions in Oakville; our in-person coaching is in Ottawa.",
        "sections": [
            ("How online tutoring works for Oakville families", """<p>Everything happens online, so there is no commute across town after school:</p>
<ul><li><strong>Live 1-on-1 video</strong> with one coach and one student, using a shared whiteboard so your teen writes the steps and the coach sees them as they happen.</li>
<li><strong>A free assessment first</strong>, also online, with a foundations check and a written plan within 24 hours.</li>
<li><strong>Personalized digital notes</strong> after every unit, and stationery shipped to your home in Oakville.</li>
<li><strong>A monthly progress note</strong> for parents.</li></ul>
<p>We are an Ottawa-based tutoring service. We do not have an office or in-person tutors in Oakville or Halton Region.</p>"""),
            ("Courses Oakville students ask about most", """<p>Many Oakville students are aiming for competitive university programs in engineering, health sciences, business and computer science, so most of our Oakville sessions focus on the Grade 12 U courses those programs require:</p>
<div class="grid" style="margin-top:8px">
<article class="card card-feature"><span class="tag">MCV4U</span><h3>Calculus &amp; Vectors</h3><p>Derivatives, optimization, and 3D vectors, lines and planes.</p><a class="card-link" href="/mcv4u-calculus-vectors-tutor-ottawa/">View MCV4U →</a></article>
<article class="card card-feature"><span class="tag">MHF4U</span><h3>Advanced Functions</h3><p>Logarithms, radians, polynomial and rational functions.</p><a class="card-link" href="/mhf4u-advanced-functions-tutor-ottawa/">View MHF4U →</a></article>
<article class="card"><span class="tag">SCH4U</span><h3>Grade 12 Chemistry</h3><p>Organic, equilibrium, energy and electrochemistry.</p><a class="card-link" href="/sch4u-chemistry-tutor-ottawa/">View SCH4U →</a></article>
<article class="card"><span class="tag">SPH4U</span><h3>Grade 12 Physics</h3><p>Dynamics, momentum, fields and light.</p><a class="card-link" href="/sph4u-physics-tutor-ottawa/">View SPH4U →</a></article>
</div>
<p>We also coach <a href="/sbi4u-biology-tutor-ottawa/">SBI4U</a>, <a href="/mdm4u-data-management-tutor-ottawa/">MDM4U</a> and every Grade 9–11 Math and Science course. See <a href="/online-tutoring-ontario/">all courses we teach online</a>.</p>"""),
            ("IB and AP students", """<p>Some Halton secondary schools offer the IB Diploma Programme or AP courses, and Oakville families often ask whether a tutor can handle both the Ontario credit and the IB or AP expectations. We can. Common requests include:</p>
<ul><li><strong>IB Math</strong> (Analysis and Approaches or Applications and Interpretation, SL and HL), including help planning the internal assessment.</li>
<li><strong>IB Chemistry, Physics and Biology</strong>, SL and HL.</li>
<li><strong>AP Calculus AB and BC</strong>, AP Chemistry, AP Physics and AP Biology.</li></ul>
<p>IB and AP students often find that the extra depth exposes small gaps from earlier grades, such as algebra in calculus or stoichiometry in chemistry. We fix those while covering the course. See <a href="/exam-prep/">exam prep</a> for the exams we prepare for.</p>"""),
            ("Fitting sessions into a busy Oakville week", """<p>Between sports, music, part-time jobs and the drive to activities, many Oakville teens have little free time on weekdays. Online sessions help because there is no travel:</p>
<ul><li>Evening sessions that start right after dinner, or weekend sessions</li>
<li>A steady weekly slot through the semester, with extra sessions before unit tests and the final exam</li>
<li>Same Eastern time zone as Ottawa, so scheduling is simple</li></ul>"""),
            ("Halton school boards and the Ontario curriculum", """<p>Oakville's English-language public and Catholic high schools are run by the Halton District School Board (HDSB) and the Halton Catholic District School Board (HCDSB). Both follow the Ontario curriculum, so course codes such as MCV4U or SCH4U mean the same thing in Oakville as anywhere else in the province. Schedules, exam formats and teaching pace can differ by school, so we plan around your teen's own course outline and test dates.</p>
<p>QueensCoaching is an independent tutoring service and is not affiliated with HDSB, HCDSB or any school.</p>"""),
            ("What parents can do", """<ul><li>Look at which Grade 12 courses your teen's target programs require, using our guide <a href="/grade-12-courses-for-university-ontario/">Which Grade 12 courses do I need?</a></li>
<li>Understand how the <a href="/top-6-average-ontario-university/">top 6 average</a> works, since required courses always count.</li>
<li>If your teen is in IB or AP, ask the school for the assessment calendar early, so internal assessments and tests do not collide.</li>
<li>Book a free online assessment. We check the foundations and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Do you offer in-person tutoring in Oakville?", "No. Tutoring for Oakville students is online only, live and 1-on-1 by video. Our in-person coaching is in Ottawa."),
            ("Can you help with IB or AP courses?", "Yes. We coach IB Math, Chemistry, Physics and Biology (SL and HL) and AP Calculus, Chemistry, Physics and Biology online, alongside the Ontario courses."),
            ("When are online sessions available?", "Evenings and weekends are the most popular times. Tell us your teen's schedule when you book the free assessment, and we will find times that fit."),
            ("How do notes and stationery work online?", "Personalized notes are sent digitally after each unit, and stationery is shipped to your home, so your teen has everything they need."),
        ],
        "related": [("Online tutoring", "All of Ontario", "/online-tutoring-ontario/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("Online Math", "Ontario curriculum", "/online-math-tutor-ontario/"), ("Top 6 average", "Guide", "/top-6-average-ontario-university/"), ("IB tutoring", "Online", "/ib-tutor-online-ontario/"), ("AP tutoring", "Online", "/ap-tutor-online/")],
    },
    {
        "slug": "how-to-choose-a-tutor", "kind": "guide", "card": "Choosing a tutor", "published": "2026-12-01",
        "title": "How to Choose a Tutor: Questions Ontario Parents Should Ask | QueensCoaching",
        "desc": "How to choose a high school math or science tutor in Ontario: what your teen needs, the questions to ask any tutor, warning signs, online versus in person, and how to tell after a few weeks whether tutoring is working.",
        "h1": "How to choose a tutor: questions Ontario parents should ask",
        "sub": "An honest checklist for families looking for a high school math or science tutor, whoever they end up choosing.",
        "answer": "Look for a tutor who knows your teen's exact course, starts by finding the specific gaps, gives you a clear plan, and keeps you informed in a way you can check. Ask about their subject knowledge, how sessions are structured and how they measure progress. A good tutor is also honest about what tutoring can and cannot do.",
        "sections": [
            ("Start with what your teen needs", """<p>Before contacting anyone, decide which of these fits best. It changes what kind of tutor to look for:</p>
<ul><li><strong>Catching up:</strong> marks have dropped, or a whole unit did not make sense. Your teen needs someone who can find and rebuild earlier skills, not just explain tonight's homework.</li>
<li><strong>Keeping up:</strong> things are fine, but the course is demanding, such as <a href="/mcv4u-calculus-vectors-tutor-ottawa/">MCV4U</a> or <a href="/sch4u-chemistry-tutor-ottawa/">SCH4U</a>. A steady weekly routine matters most.</li>
<li><strong>Exam preparation:</strong> a final exam, EQAO or an AP or IB exam is coming. Your teen needs a plan built backwards from the exam date.</li>
<li><strong>Getting ahead:</strong> previewing next year's course, often in the summer.</li></ul>"""),
            ("Questions to ask any tutor", """<ol><li><strong>Which courses do you teach, by course code?</strong> "High school math" is broad. Someone strong in MPM2D may not know MCV4U vectors in depth.</li>
<li><strong>How do you find out where my teen is struggling?</strong> Look for a starting assessment, not just "bring your homework".</li>
<li><strong>What happens in a typical session?</strong> Ask how much time is spent explaining versus your teen solving problems themselves.</li>
<li><strong>How do you handle gaps from earlier grades?</strong> Many Grade 11 and 12 struggles start in Grade 9 or 10.</li>
<li><strong>Will we get a plan in writing?</strong> A plan makes it clear what will be covered and when.</li>
<li><strong>How will you keep parents informed?</strong> Ask how often, and in what form.</li>
<li><strong>What is your background in this subject?</strong> Ask about education and experience with Ontario courses. Private tutors in Ontario do not need a teaching licence, so it is fair to ask.</li>
<li><strong>Is it 1-on-1, in person or online, and who exactly will teach my teen?</strong></li>
<li><strong>What are the costs and commitments?</strong> Ask about fees, scheduling, cancellations and whether there is a minimum term.</li>
<li><strong>What do you expect from my teen between sessions?</strong> Progress usually needs practice in between.</li></ol>"""),
            ("Warning signs", """<ul><li><strong>Guaranteed marks or results.</strong> No honest tutor can promise a specific mark. Results vary by learner.</li>
<li><strong>Doing the work for the student.</strong> Finishing homework or assignments for a teen does not help on tests and can raise academic integrity problems.</li>
<li><strong>No plan.</strong> If sessions are only about tonight's homework, earlier gaps may never get fixed.</li>
<li><strong>Vague answers</strong> about the course content, qualifications or costs.</li>
<li><strong>Pressure to decide on the spot</strong> without time to think.</li></ul>"""),
            ("Online or in person?", """<p>Both can work well. In-person sessions suit students who focus better with someone beside them. Online sessions remove travel time and widen your choice to tutors who know your teen's exact course well, wherever they live. For online tutoring, ask whether sessions are live, whether there is a shared whiteboard so the tutor can see your teen's working, and how notes are shared. Our page <a href="/online-tutoring-ontario/">Online tutoring in Ontario</a> explains how we run online sessions.</p>"""),
            ("How to tell if tutoring is working", """<p>Give it four to six weeks before judging. Then look for:</p>
<ul><li>Your teen can explain how they solved a problem, not just the answer</li>
<li>Homework takes less time, with less frustration</li>
<li>Fewer repeated mistakes of the same kind on quizzes and tests</li>
<li>More confidence about starting questions alone</li></ul>
<p>Marks often follow a little later than these signs, because the next test may cover a unit taught before the gap was fixed.</p>"""),
            ("How QueensCoaching answers these questions", """<p>For transparency, here are our answers. We teach Grade 9–12 Math and Science by Ontario course code, 1-on-1, in person in Ottawa or live online. Every student starts with a free assessment and foundations check, and parents get a written plan within 24 hours. Personalized notes and stationery are included, and parents get a monthly progress note. Founder and lead coach <a href="/about-harleen-kaur/">Harleen Kaur</a> holds a B.Sc. and M.Sc. We share pricing after the assessment, and there is no obligation.</p>"""),
            ("What parents can do", """<ul><li>Write down what your teen needs (catch up, keep up, exam prep or get ahead) before you start calling.</li>
<li>Ask every tutor the same questions above, and compare the answers.</li>
<li>Include your teen. A student who feels comfortable with the tutor asks more questions.</li>
<li>Agree on a check-in date after four to six weeks to review progress together.</li></ul>"""),
        ],
        "faq": [
            ("How many tutoring sessions a week does a high school student need?", "It depends on the goal. Many students start with one or two sessions a week, then add more before exams. A good tutor recommends a plan after assessing your teen, not before."),
            ("Does a tutor need to be a certified teacher in Ontario?", "No. Private tutors in Ontario do not need a teaching licence. Ask about their subject background, experience with Ontario courses and how they teach."),
            ("When is the best time to start tutoring?", "Before marks drop is easiest: at the start of a semester or the summer before a demanding course. Starting mid-course still helps, especially before the final exam."),
            ("What if my teen does not click with the tutor?", "Talk to the tutor first; small changes in pace or style often help. If it still is not working after a few weeks, it is fine to try someone else."),
        ],
        "related": [("How it works", "Our approach", "/how-it-works/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/"), ("About", "Harleen Kaur", "/about-harleen-kaur/"), ("January exams", "Guide", "/how-to-prepare-for-january-exams/"), ("Courses", "All courses", "/courses/")],
    },
    {
        "slug": "online-physics-tutor-ontario", "kind": "hub", "online": True, "card": "Online Physics tutoring",
        "eyebrow": "Live 1-on-1 online Physics tutoring", "service": "Physics tutoring",
        "title": "Online Physics Tutor (Ontario Curriculum): SPH3U, SPH4U, SPH4C | QueensCoaching",
        "desc": "Live 1-on-1 online Physics tutoring for the Ontario curriculum: SPH3U, SPH4U and SPH4C, plus AP and IB Physics. We rebuild the math behind every formula. Online and summer school students welcome. Book a free assessment.",
        "h1": "Online Physics tutor for the Ontario curriculum",
        "sub": "Live 1-on-1 SPH3U, SPH4U and SPH4C coaching by video, for students anywhere in Ontario, including students taking Physics through an online or summer school.",
        "answer": "QueensCoaching offers live 1-on-1 online Physics tutoring that follows the Ontario curriculum for SPH3U, SPH4U and SPH4C, plus AP and IB Physics. Students draw diagrams and solve problems on a shared whiteboard, and we rebuild the algebra, trigonometry and vectors behind each formula. Every student starts with a free assessment.",
        "sections": [
            ("How online physics sessions work", """<ul><li><strong>Diagrams first.</strong> On the shared whiteboard, your teen sketches each situation: a free-body diagram, a vector triangle or a ray diagram. The coach sees it live and corrects the setup before any math starts.</li>
<li><strong>One problem-solving routine</strong> used every time, so tests feel familiar.</li>
<li><strong>Math rebuilt as needed.</strong> If a question fails because of trig or rearranging a formula, we stop and fix that skill.</li>
<li><strong>Digital notes</strong> with worked examples, stationery shipped within Canada, and practice tests before every unit test and the final exam.</li></ul>"""),
            ("The routine we teach, with an example", """<p>Here is an SPH3U kinematics question: a car speeds up uniformly from 12 m/s to 30 m/s in 6.0 s. Find its acceleration and the distance it travels.</p>
<ol><li><strong>Draw it.</strong> A car moving right, with arrows showing the starting and final velocity.</li>
<li><strong>List what you know.</strong> v<sub>1</sub> = 12 m/s, v<sub>2</sub> = 30 m/s, Δt = 6.0 s. Unknowns: a and Δd.</li>
<li><strong>Choose the equations.</strong> a = (v<sub>2</sub> − v<sub>1</sub>) ÷ Δt, and Δd = ½(v<sub>1</sub> + v<sub>2</sub>)Δt.</li>
<li><strong>Solve.</strong> a = (30 − 12) ÷ 6.0 = 3.0 m/s². Δd = ½(12 + 30)(6.0) = 126 m.</li>
<li><strong>Check.</strong> Units are right, and the answer is reasonable: at an average speed of 21 m/s for 6.0 s, the car covers 21 × 6.0 = 126 m. ✓</li></ol>
<p>Most lost physics marks come from skipping steps 1 and 2. The same routine scales up to SPH4U dynamics, momentum and fields.</p>"""),
            ("Physics courses we coach online", """<div class="grid" style="margin-top:8px">
<article class="card card-feature"><span class="tag">SPH3U</span><h3>Grade 11 Physics</h3><p>Kinematics, forces, energy, waves and sound, electricity and magnetism.</p><a class="card-link" href="/sph3u-physics-tutor-ottawa/">View SPH3U →</a></article>
<article class="card card-feature"><span class="tag">SPH4U</span><h3>Grade 12 Physics</h3><p>Dynamics, energy and momentum, fields, the wave nature of light, modern physics.</p><a class="card-link" href="/sph4u-physics-tutor-ottawa/">View SPH4U →</a></article>
<article class="card"><span class="tag">AP &amp; IB</span><h3>AP and IB Physics</h3><p>AP Physics 1, 2 and C, and IB Physics SL and HL, alongside the Ontario courses.</p><a class="card-link" href="/exam-prep/">Exam prep →</a></article>
</div>
<p>We also coach SPH4C (Grade 12 College Physics). Read <a href="/is-sph4u-hard/">Is SPH4U hard?</a> for what to expect in Grade 12.</p>"""),
            ("Taking Physics online or in summer school?", """<p>Some students take SPH4U through an online or summer school to fit MCV4U, SCH4U and SBI4U into Grade 12. Physics is hard to learn from reading alone, because so much of it is about setting up problems. We tutor alongside these courses, following the same Ontario curriculum. QueensCoaching does not grant credits; the credit always comes from the student's school.</p>"""),
            ("Physics needs math", """<p>SPH4U uses algebra, trigonometry and vectors in almost every question, and many students take it alongside MHF4U or MCV4U. If math is the bigger obstacle, our <a href="/online-math-tutor-ontario/">online Math tutoring</a> covers those courses too. Live in Ottawa? See <a href="/physics-tutor-ottawa/">Physics tutor in Ottawa</a> for in-person coaching, or <a href="/online-tutoring-ontario/">Online tutoring in Ontario</a> for every subject we teach online.</p>"""),
            ("What parents can do", """<ul><li>Ask your teen to talk through one homework problem. If they cannot draw the situation, the gap is the physics idea; if they set it up but get the wrong number, it is the math.</li>
<li>Check whether target programs require SPH4U. Many engineering and physical science programs do.</li>
<li>Get help before the Forces unit in SPH3U or the Dynamics unit in SPH4U, where vectors first matter.</li>
<li>Book a free assessment for a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Can you teach physics diagrams online?", "Yes. Students draw free-body diagrams, vectors and ray diagrams on a shared whiteboard during the live session, and the coach corrects them in real time."),
            ("Can you help with an online or summer school SPH4U course?", "Yes. We follow the Ontario curriculum for SPH4U wherever it is taken. We do not grant credits; the credit comes from the student's school."),
            ("Do you coach AP or IB Physics?", "Yes. We coach AP Physics 1, 2 and C and IB Physics SL and HL online."),
            ("How much does online Physics tutoring cost?", "Every student's needs are different, so we share pricing after the free assessment, along with a written plan."),
        ],
        "related": [("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("SPH3U", "Grade 11 Physics", "/sph3u-physics-tutor-ottawa/"), ("Is SPH4U hard?", "Guide", "/is-sph4u-hard/"), ("Online Math", "Ontario curriculum", "/online-math-tutor-ontario/"), ("Physics", "Tutor in Ottawa", "/physics-tutor-ottawa/")],
    },
    {
        "slug": "is-sph4u-hard", "kind": "guide", "card": "Grade 12 Physics", "published": "2026-12-01",
        "title": "Is SPH4U Hard? Grade 12 Physics Explained for Parents & Students | QueensCoaching",
        "desc": "Is SPH4U (Grade 12 Physics) hard? What makes it a step up from SPH3U, the hardest units, the math it uses, warning signs, and how to do well. A plain-English guide for Ontario families.",
        "h1": "Is SPH4U hard? Grade 12 Physics explained",
        "sub": "A plain-English guide for Ontario parents and students: what changes from Grade 11 Physics, where students get stuck, and how to do well.",
        "answer": "SPH4U is one of the more demanding Grade 12 courses, because it combines abstract ideas, such as fields and relativity, with heavy use of algebra, trigonometry and vectors. Most students find Dynamics and the fields unit the hardest. Students with solid SPH3U and Grade 11 math skills who practise problem solving step by step usually do well.",
        "sections": [
            ("What is SPH4U?", """<p>SPH4U is the Ontario Grade 12 Physics course, University Preparation. Its prerequisite is Grade 11 Physics (SPH3U). Alongside scientific investigation skills, it has five content strands:</p>
<ul><li><strong>Dynamics</strong>: motion in two dimensions, forces, friction, and uniform circular motion</li>
<li><strong>Energy and Momentum</strong>: work, energy, impulse, momentum and collisions</li>
<li><strong>Gravitational, Electric and Magnetic Fields</strong>: field theory, orbits, Coulomb's law and charges in fields</li>
<li><strong>The Wave Nature of Light</strong>: interference, diffraction and polarization</li>
<li><strong>Revolutions in Modern Physics</strong>: quantum mechanics and special relativity</li></ul>
<p>See the full <a href="/sph4u-physics-tutor-ottawa/">SPH4U course page</a> for how we coach each unit.</p>"""),
            ("Why do students find SPH4U hard?", """<ul><li><strong>Two dimensions instead of one.</strong> SPH3U motion is mostly in a straight line. SPH4U splits forces and velocities into components, so every problem needs vectors and trig.</li>
<li><strong>Several ideas in one question.</strong> A collision problem can need momentum, energy and kinematics together.</li>
<li><strong>Abstract topics.</strong> Fields, wave interference and relativity cannot be seen directly, so students have to reason with models.</li>
<li><strong>Heavy math.</strong> Rearranging formulas, scientific notation, square roots and trig appear in almost every question.</li>
<li><strong>Timing.</strong> SPH4U is often taken in the same year as MCV4U and SCH4U, when marks count for university.</li></ul>"""),
            ("SPH3U vs SPH4U: what changes", """<div class="table-wrap"><table class="compare"><thead><tr><th></th><th>SPH3U · Grade 11</th><th>SPH4U · Grade 12</th></tr></thead><tbody>
<tr><td><strong>Motion</strong></td><td>Mostly one dimension</td><td>Two dimensions, projectiles, circular motion</td></tr>
<tr><td><strong>Forces</strong></td><td>Newton's laws, simple free-body diagrams</td><td>Inclines, friction, connected objects, frames of reference</td></tr>
<tr><td><strong>Energy</strong></td><td>Work, energy, power</td><td>Adds momentum, impulse and collisions</td></tr>
<tr><td><strong>Electricity and magnetism</strong></td><td>Circuits and electromagnetism</td><td>Electric, magnetic and gravitational fields</td></tr>
<tr><td><strong>Waves</strong></td><td>Sound and mechanical waves</td><td>The wave nature of light</td></tr>
<tr><td><strong>Math</strong></td><td>Algebra, basic trig</td><td>Vectors, components, trig, scientific notation throughout</td></tr>
</tbody></table></div>"""),
            ("Which SPH4U units are hardest?", """<div class="table-wrap"><table class="compare"><thead><tr><th>Unit</th><th>What students find tricky</th><th>The basics behind it</th></tr></thead><tbody>
<tr><td>Dynamics</td><td>Forces on inclines, connected masses, circular motion</td><td>Free-body diagrams, vector components, SOH CAH TOA</td></tr>
<tr><td>Energy and momentum</td><td>Choosing between energy and momentum, 2D collisions</td><td>Rearranging formulas, solving systems</td></tr>
<tr><td>Fields</td><td>Picturing fields, inverse-square relationships, charges moving in fields</td><td>Exponents, scientific notation, vectors</td></tr>
<tr><td>Wave nature of light</td><td>Interference patterns, double-slit and diffraction calculations</td><td>Trig, small measurements and unit conversions</td></tr>
<tr><td>Modern physics</td><td>Time dilation, photons and the photoelectric effect</td><td>Square roots, exponents, very large and small numbers</td></tr>
</tbody></table></div>
<p>Dynamics comes first in many schools and sets the tone. A strong start there makes the rest of the course much easier.</p>"""),
            ("A typical SPH4U Dynamics question", """<p>Here is the kind of question where marks are often lost. A student pulls a 2.0 kg box across a level floor with a force of 15 N at 30° above the horizontal. The coefficient of kinetic friction is 0.30. Find the box's acceleration (use g = 9.8 N/kg).</p>
<ol><li><strong>Draw the free-body diagram:</strong> gravity down, the normal force up, friction backwards, and the 15 N pull at 30°.</li>
<li><strong>Split the pull into components:</strong> F<sub>x</sub> = 15 cos 30° ≈ 12.99 N forward, and F<sub>y</sub> = 15 sin 30° = 7.5 N upward.</li>
<li><strong>Find the normal force:</strong> the floor only has to support what the pull does not, so F<sub>N</sub> = mg − F<sub>y</sub> = (2.0)(9.8) − 7.5 = 12.1 N.</li>
<li><strong>Find friction:</strong> F<sub>f</sub> = μF<sub>N</sub> = 0.30 × 12.1 ≈ 3.63 N.</li>
<li><strong>Apply Newton's second law:</strong> F<sub>net</sub> = 12.99 − 3.63 = 9.36 N, so a = 9.36 ÷ 2.0 ≈ 4.7 m/s² forward.</li></ol>
<p>The most common mistake is step 3: using F<sub>N</sub> = mg = 19.6 N, which gives friction of 5.88 N and an acceleration of about 3.6 m/s². The physics idea is simple; the marks depend on vector components and a careful diagram.</p>"""),
            ("Signs your teen needs help in SPH4U", """<ul><li>They understand the lesson but cannot start a new problem</li>
<li>Free-body diagrams are rushed or skipped</li>
<li>Answers come out with the wrong units or impossible values</li>
<li>Marks drop in Dynamics, often the first unit</li>
<li>Physics homework is taking longer than math and chemistry combined</li></ul>
<p>Most of these point to a specific math skill or a Grade 11 physics idea, not to the whole course.</p>"""),
            ("How to do well in SPH4U", """<ul><li><strong>Use the same routine every time:</strong> draw it, list knowns and unknowns, choose the equation, solve, check the units.</li>
<li><strong>Refresh vectors and trig</strong> before Dynamics starts.</li>
<li><strong>Explain concepts in words.</strong> Tests include "explain why" questions on fields and light, not just calculations.</li>
<li><strong>Keep a one-page equation sheet</strong> with what each symbol means and its units.</li>
<li><strong>Do practice tests under time</strong> before each unit test and the final exam.</li></ul>
<p>Our guide <a href="/how-to-prepare-for-january-exams/">How to prepare for January exams</a> has a four-week review plan.</p>"""),
            ("What parents can do", """<ul><li>Check whether target programs need SPH4U. Many Ontario engineering and physical science programs do. See <a href="/grade-12-courses-for-university-ontario/">Which Grade 12 courses do I need?</a></li>
<li>Ask your teen to explain one problem to you. If they cannot draw the situation, the gap is the physics; if the setup is right but the answer is wrong, it is the math.</li>
<li>If SPH4U, MCV4U and SCH4U are in the same semester, plan support from the first week.</li>
<li>Book a free assessment. We check the SPH3U and math skills SPH4U depends on and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Is SPH4U harder than SPH3U?", "Most students find it harder, because motion moves into two dimensions and the topics become more abstract. Students with strong SPH3U and trig skills find the jump smaller."),
            ("What is the hardest unit in SPH4U?", "Many students find Dynamics hardest because of vectors and free-body diagrams, while others struggle most with fields. Both depend on math skills that can be strengthened."),
            ("Do I need calculus for SPH4U?", "No. SPH4U does not require MCV4U, but it uses algebra, trigonometry and vectors throughout. Taking MHF4U or MCV4U at the same time can help."),
            ("Can you help with SPH4U taken online or in summer school?", "Yes. We follow the same Ontario curriculum whether SPH4U is taken in day school, summer school or online. The credit comes from the student's school."),
        ],
        "related": [("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("SPH3U", "Grade 11 Physics", "/sph3u-physics-tutor-ottawa/"), ("Online Physics", "Ontario curriculum", "/online-physics-tutor-ontario/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("Physics", "Tutor in Ottawa", "/physics-tutor-ottawa/")],
    },
    {
        "slug": "online-biology-tutor-ontario", "kind": "hub", "online": True, "card": "Online Biology tutoring",
        "eyebrow": "Live 1-on-1 online Biology tutoring", "service": "Biology tutoring",
        "title": "Online Biology Tutor (Ontario Curriculum): SBI3U, SBI4U, SBI3C | QueensCoaching",
        "desc": "Live 1-on-1 online Biology tutoring for the Ontario curriculum: SBI3U, SBI4U and SBI3C, plus AP and IB Biology. Less memorizing, more explaining: diagrams, genetics problems and long answers. Book a free assessment.",
        "h1": "Online Biology tutor for the Ontario curriculum",
        "sub": "Live 1-on-1 SBI3U, SBI4U and SBI3C coaching by video for students anywhere in Ontario, with a focus on turning memorized facts into answers that earn full marks.",
        "answer": "QueensCoaching offers live 1-on-1 online Biology tutoring that follows the Ontario curriculum for SBI3U, SBI4U and SBI3C, plus AP and IB Biology. Students draw processes, solve genetics problems and practise long answers on a shared whiteboard, and receive personalized digital notes. Every student starts with a free assessment.",
        "sections": [
            ("What an online biology session looks like", """<p>Biology tutoring should not be someone reading slides aloud. In our sessions the student does most of the talking and drawing:</p>
<ol><li><strong>Blank-page recall.</strong> Your teen starts by drawing last week's topic from memory, such as the steps of mitosis or the path of blood through the heart. The gaps show up in two minutes.</li>
<li><strong>New material as a story.</strong> The coach builds the next process on the whiteboard, one cause and effect at a time, instead of as a list of terms.</li>
<li><strong>Test-style questions.</strong> Your teen answers out loud, then in writing. The coach marks it the way a teacher would and shows which point is missing.</li>
<li><strong>A one-page summary.</strong> Digital notes are sent after each unit, and stationery is shipped within Canada.</li></ol>"""),
            ("Biology courses we coach online", """<div class="grid" style="margin-top:8px">
<article class="card card-feature"><span class="tag">SBI4U</span><h3>Grade 12 Biology</h3><p>Biochemistry, metabolic processes, molecular genetics, homeostasis and population dynamics.</p><a class="card-link" href="/sbi4u-biology-tutor-ottawa/">View SBI4U →</a></article>
<article class="card card-feature"><span class="tag">SBI3U</span><h3>Grade 11 Biology</h3><p>Diversity, evolution, genetics, animal systems and plants.</p><a class="card-link" href="/sbi3u-biology-tutor-ottawa/">View SBI3U →</a></article>
<article class="card"><span class="tag">SBI3C</span><h3>Grade 11 College Biology</h3><p>Cells, microbiology, genetics, mammal anatomy and plants in the environment.</p><a class="card-link" href="/sbi3c-college-biology-tutor-ottawa/">View SBI3C →</a></article>
</div>
<p>We also coach AP Biology and IB Biology (SL and HL), and the Grade 9 and 10 science courses that lead into biology: <a href="/snc1w-grade-9-science-tutor-ottawa/">SNC1W</a> and <a href="/snc2d-grade-10-science-tutor-ottawa/">SNC2D</a>.</p>"""),
            ("An example: where genetics marks are lost", """<p>Here is an SBI3U-style question. Cystic fibrosis is a recessive condition. Two parents do not have it, but both are carriers (Aa). Their son does not have the condition. What is the probability that he is a carrier?</p>
<ol><li><strong>Set up the cross.</strong> Aa × Aa gives AA, Aa, Aa and aa in equal shares.</li>
<li><strong>Use the information in the question.</strong> The son does not have the condition, so aa is ruled out. Three equally likely outcomes are left: AA, Aa, Aa.</li>
<li><strong>Count the carriers.</strong> Two of those three are Aa, so the probability is <strong>2/3</strong>.</li></ol>
<p>Many students answer 1/2, because two of the four boxes say Aa. Their Punnett square is perfect. The lost mark comes from not using the sentence "does not have the condition". That is a reading and reasoning skill, and it is what we practise.</p>"""),
            ("Matching the help to the problem", """<p>"Bad at biology" usually means one of four different things, and each one needs a different fix:</p>
<div class="table-wrap"><table class="compare"><thead><tr><th>What you see</th><th>What is usually going on</th><th>What we work on</th></tr></thead><tbody>
<tr><td>Studies for hours, still forgets</td><td>Rereading instead of recalling</td><td>Blank-page drawing and spaced review</td></tr>
<tr><td>Good on multiple choice, weak on long answers</td><td>Knows the terms, not the links between them</td><td>Cause-and-effect sentences</td></tr>
<tr><td>Loses marks on data questions</td><td>Unsure how to read graphs or control variables</td><td>Graph reading and lab-style questions</td></tr>
<tr><td>Lost in SBI4U biochemistry</td><td>Grade 11 chemistry ideas are missing</td><td>Bonding, polarity and functional groups</td></tr>
</tbody></table></div>"""),
            ("Biology students taking an online or summer credit", """<p>Biology is a popular choice for online credits, because it looks like a course you can read your way through. The reading is the easy part. What is missing is someone to say, "That explanation is not complete yet." We tutor alongside these courses and follow the same Ontario expectations. QueensCoaching does not grant credits; the credit comes from the student's school. If you are weighing this route, read <a href="/summer-school-online-credits-university-admission/">how summer and online credits are treated in university admission</a>.</p>"""),
            ("What parents can do", """<ul><li>Pick any diagram in the textbook, cover the labels and ask your teen to explain it to you. You do not need to know the answer to hear whether the story makes sense.</li>
<li>Compare the multiple-choice and written sections of the last test. A big difference tells you what to work on.</li>
<li>If SBI4U is planned, check that your teen is comfortable with Grade 11 chemistry basics. Our guide <a href="/is-sbi4u-hard/">Is SBI4U hard?</a> explains why.</li>
<li>Book a free assessment for a written plan within 24 hours.</li></ul>
<p>See every subject we teach by video on our <a href="/online-tutoring-ontario/">online tutoring page</a>.</p>"""),
        ],
        "faq": [
            ("Can biology really be taught well online?", "Yes. Most of biology is processes and diagrams, and those work well on a shared whiteboard where the student draws and the coach corrects. Hands-on labs stay with the school; we help with the lab questions and reports."),
            ("Do you help with lab reports?", "Yes. We help students understand variables, data, sources of error and how to write a clear conclusion. The report itself stays the student's own work."),
            ("My teen wants to study health sciences. Which biology course is needed?", "Many health science, nursing and life science programs at Ontario universities ask for SBI4U, which needs SBI3U first. College programs often accept SBI3C. Check each program's admission page."),
            ("Do you offer in-person biology tutoring?", "In-person coaching is available in Ottawa. Everywhere else, sessions are live online by video."),
        ],
        "related": [("SBI4U", "Grade 12 Biology", "/sbi4u-biology-tutor-ottawa/"), ("SBI3U", "Grade 11 Biology", "/sbi3u-biology-tutor-ottawa/"), ("SBI3C", "College Biology", "/sbi3c-college-biology-tutor-ottawa/"), ("Is SBI4U hard?", "Guide", "/is-sbi4u-hard/"), ("Is SBI3U hard?", "Guide", "/is-sbi3u-hard/"), ("Biology", "Tutor in Ottawa", "/biology-tutor-ottawa/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/")],
    },
    {
        "slug": "sch4u-online-course-help", "kind": "guide", "card": "Online & summer SCH4U", "published": "2026-12-15",
        "title": "Taking SCH4U Online or in Summer School? How to Keep Up | QueensCoaching",
        "desc": "Taking Grade 12 Chemistry (SCH4U) online or in summer school? Where students stall in each unit, a ten-minute readiness check, how to handle labs and the final exam, and a plan for catching up.",
        "h1": "Taking SCH4U online or in summer school? How to keep up",
        "sub": "Where students stall in online Grade 12 Chemistry, unit by unit, and what to do about it before it costs marks.",
        "answer": "Online and summer SCH4U cover the same five Ontario units as day school, but no one is beside you when a calculation goes wrong. Keep up by checking your Grade 11 mole and stoichiometry skills before you start, writing out every calculation by hand, and leaving the most time for equilibrium. QueensCoaching tutors alongside these courses; the credit comes from your school.",
        "sections": [
            ("Are you ready to start? A ten-minute check", """<p>SCH4U assumes the mole is automatic. Try this without notes: 10.0 g of calcium carbonate reacts completely with excess hydrochloric acid. What mass of carbon dioxide forms?</p>
<p>CaCO<sub>3</sub> + 2HCl → CaCl<sub>2</sub> + H<sub>2</sub>O + CO<sub>2</sub></p>
<ol><li><strong>Mass to moles:</strong> 10.0 g ÷ 100.09 g/mol = 0.0999 mol CaCO<sub>3</sub>.</li>
<li><strong>Mole ratio:</strong> the equation is 1 to 1, so 0.0999 mol CO<sub>2</sub> forms.</li>
<li><strong>Moles to mass:</strong> 0.0999 mol × 44.01 g/mol = <strong>4.40 g CO<sub>2</sub></strong>.</li></ol>
<p>If that took a few minutes, you are ready. If you were unsure which number to divide by, spend the first days on Grade 11 review, because the same three steps sit inside most energy, equilibrium and electrochemistry problems. If writing the equation was the problem, start with <a href="/how-to-balance-chemical-equations/">how to balance chemical equations</a>.</p>"""),
            ("Where online SCH4U students stall, unit by unit", """<div class="table-wrap"><table class="compare"><thead><tr><th>Unit</th><th>Why it stalls without a teacher nearby</th><th>What helps</th></tr></thead><tbody>
<tr><td>Organic Chemistry</td><td>Naming looks easy on video, then every molecule seems to be an exception</td><td>Draw and name a few molecules daily; build a reaction map on one page</td></tr>
<tr><td>Structure and Properties</td><td>3D shapes are flat on a screen</td><td>Use a model kit, or balloons or toothpicks, for molecular shapes</td></tr>
<tr><td>Energy Changes and Rates</td><td>Sign errors in enthalpy and Hess's law</td><td>Write the sign and the units on every line</td></tr>
<tr><td>Chemical Systems and Equilibrium</td><td>Longest problems in the course, and weak algebra shows</td><td>Set up the same ICE table every time; plan extra days</td></tr>
<tr><td>Electrochemistry</td><td>Often squeezed into the last week</td><td>Start it early; practise half-reactions before cells</td></tr>
</tbody></table></div>
<p>Schools may teach the units in a different order. Whatever the order, give equilibrium the most room.</p>"""),
            ("A study loop made for chemistry", """<ol><li><strong>Watch or read with a pencil.</strong> Pause before each worked solution and try the next line yourself.</li>
<li><strong>Solve on paper, not in your head or only on screen.</strong> Typed answers hide the line where things went wrong.</li>
<li><strong>Sort your mistakes.</strong> Mark each one as chemistry (wrong idea), math (wrong algebra) or care (sign, unit, rounding). After two weeks you will see a pattern.</li>
<li><strong>Mix the units.</strong> Twice a week, do three questions from older units. Organic names fade quickly when the course moves on.</li>
<li><strong>Book help by topic.</strong> "I do not get equilibrium" is hard to fix. "I do not know when I can ignore x" takes one session.</li></ol>"""),
            ("Labs, tests and the final exam", """<p>Ask these questions in the first week, because the answers vary between schools:</p>
<ul><li><strong>How are labs done?</strong> Some courses use simulations or videos with supplied data; others ask for an in-person day. Either way, you will still write up results, so learn what the school expects.</li>
<li><strong>Where is the final exam written?</strong> Under the Ontario policy that took effect in September 2026, exams for online courses offered by school boards are generally written in person, unless the board can provide secure online proctoring. Private schools may proctor online.</li>
<li><strong>How much is it worth?</strong> The same policy sets a written exam worth 25% of the final mark in Grade 11 and 12 science courses. Check your own course outline, especially for summer and private school credits. The details are on <a href="https://www.ontario.ca/page/growing-success-assessment-evaluation-and-reporting-ontario-schools-kindergarten-grade-12" target="_blank" rel="noopener">ontario.ca</a>.</li>
<li><strong>What can you bring?</strong> Find out which data sheet and calculator are allowed, and practise with those.</li></ul>"""),
            ("Already behind? A catch-up order that works", """<p>Do not simply restart from lesson one. Catch up in the order the chemistry needs:</p>
<ol><li>Find the last unit test you would be happy to rewrite. Start after it.</li>
<li>Fix one calculation skill that blocks several units, usually stoichiometry or rearranging formulas.</li>
<li>Do the current unit at the same time, even if slowly, so the gap stops growing.</li>
<li>Fill in descriptive topics, such as polymers, last. They are easier to learn quickly.</li>
<li>Tell the teacher. Online teachers can often suggest which tasks matter most, and they can only help if they know.</li></ol>
<p>If the plan needs more weeks than the course has left, talk to the school about its deadlines before the drop date passes.</p>"""),
            ("What parents can do", """<ul><li>In the first week, ask to see three things: the course outline, the test dates and the exam location.</li>
<li>Once a week, ask for one completed calculation on paper. Neat steps with units are a good sign. Only a final answer is not.</li>
<li>If your teen needs SCH4U for a program, check how the university treats online and summer courses. See our <a href="/summer-school-online-credits-university-admission/">guide to summer and online credits</a>.</li>
<li>Get help before equilibrium, not after it. A free assessment checks the Grade 11 skills underneath and gives you a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Is SCH4U a good course to take in summer school?", "It can be, for a student with strong SCH3U skills and a clear summer. It is a lot of problem solving in a few weeks, so a student who found the mole difficult should review first or consider a regular semester."),
            ("Can I take SCH4U and another course at the same time online?", "Many students do, but plan your weeks around the equilibrium and electrochemistry units, which need the most practice time. Avoid stacking two heavy math-based courses in one summer."),
            ("Do online SCH4U courses include labs?", "Scientific investigation is part of the Ontario curriculum, so some form of lab work is included. How it is done, such as simulations or in-person days, depends on the school."),
            ("Can QueensCoaching give me the SCH4U credit?", "No. We are a tutoring service. We teach the same curriculum alongside your course, and your school grants the credit."),
        ],
        "related": [("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SCH3U vs SCH4U", "Guide", "/sch3u-vs-sch4u/"), ("Balancing equations", "Guide", "/how-to-balance-chemical-equations/"), ("Online Chemistry", "Ontario curriculum", "/online-chemistry-tutor-ontario/"), ("Summer & online credits", "Guide", "/summer-school-online-credits-university-admission/")],
    },
    {
        "slug": "mcv4u-online-course-help", "kind": "guide", "card": "Online & summer MCV4U", "published": "2026-12-15",
        "title": "Taking MCV4U Online or in Summer School? How to Keep Up | QueensCoaching",
        "desc": "Taking Calculus and Vectors (MCV4U) online or in summer school? How many hours to plan, whether to take it with MHF4U, the algebra that costs the most marks, and how to handle vectors on a screen.",
        "h1": "Taking MCV4U online or in summer school? How to keep up",
        "sub": "How to plan the hours, when to pair it with Advanced Functions, and how to keep the algebra from sinking the calculus.",
        "answer": "MCV4U works well online or in summer if Advanced Functions (MHF4U) is fresh and you protect enough hours. An Ontario credit is planned around 110 hours, so a six-week summer course means roughly 18 hours a week. Treat it as two courses, calculus and then vectors, and do not leave vectors for the final days. Your school grants the credit; a tutor helps you earn it.",
        "sections": [
            ("How many hours does it really take?", """<p>A full Ontario credit is designed around 110 hours of scheduled learning time. The total does not shrink because the calendar does:</p>
<div class="table-wrap"><table class="compare"><thead><tr><th>Course length</th><th>Hours per week to reach 110</th><th>What that feels like</th></tr></thead><tbody>
<tr><td>4 weeks</td><td>about 27 to 28</td><td>A full-time commitment; no room for a family trip</td></tr>
<tr><td>6 weeks</td><td>about 18</td><td>Three to four hours every weekday</td></tr>
<tr><td>10 weeks</td><td>11</td><td>A steady evening and weekend routine</td></tr>
<tr><td>18 weeks</td><td>about 6</td><td>Close to an hour a day, like a regular semester</td></tr>
</tbody></table></div>
<p>Before you register, put those hours on a real calendar with work shifts, camps and other courses. If they do not fit, choose a longer course.</p>"""),
            ("Should you take MCV4U with MHF4U?", """<p>Ontario requires MHF4U before MCV4U or at the same time. Both are allowed, but they are not equal when a course is online or short:</p>
<ul><li><strong>MHF4U first</strong> is the safer order. Calculus uses its factoring, rational functions, trig and logarithms almost at once.</li>
<li><strong>Both in one regular semester</strong> can work for strong math students if the two courses are paced so that each topic arrives in time.</li>
<li><strong>Both in one summer</strong> is risky. You would need the trig and logarithms from MHF4U for calculus before you have had time to practise them.</li></ul>
<p>Taking MHF4U online as well? See <a href="/mhf4u-online-course-help/">our MHF4U online guide</a> and leave a gap between the two if you can.</p>"""),
            ("The calculus is one line. The algebra is three.", """<p>Try this without notes: find and fully factor the derivative of f(x) = x<sup>2</sup>(2x − 3)<sup>3</sup>.</p>
<ol><li><strong>Product and chain rules:</strong> f′(x) = 2x(2x − 3)<sup>3</sup> + x<sup>2</sup> · 3(2x − 3)<sup>2</sup> · 2.</li>
<li><strong>Tidy the second term:</strong> f′(x) = 2x(2x − 3)<sup>3</sup> + 6x<sup>2</sup>(2x − 3)<sup>2</sup>.</li>
<li><strong>Take out the common factor</strong> 2x(2x − 3)<sup>2</sup>: f′(x) = 2x(2x − 3)<sup>2</sup>[(2x − 3) + 3x].</li>
<li><strong>Simplify:</strong> f′(x) = 2x(2x − 3)<sup>2</sup>(5x − 3).</li></ol>
<p>Check with x = 1: the factored form gives 2(1)(−1)<sup>2</sup>(2) = 4. Line 1 gives 2(−1)<sup>3</sup> + 1 · 3 · (−1)<sup>2</sup> · 2 = −2 + 6 = 4. ✓</p>
<p>Only step 1 is calculus. Yet without steps 3 and 4 you cannot find where the derivative is zero (x = 0, 3/5 and 3/2), so curve sketching and optimization stop there. In a self-paced course, an automatic quiz may only tell you the final answer is wrong. You have to find the line yourself, or have someone look at your page.</p>"""),
            ("A plan that gives vectors its share", """<p>Vectors is a full strand of the course, but it often comes last, when energy and time are short. Divide the course like this:</p>
<ol><li><strong>Before day one:</strong> three or four short sessions on factoring, exponent laws, rational expressions and solving systems of equations.</li>
<li><strong>First half:</strong> limits, derivative rules, curve sketching and optimization. Keep a running page of derivative rules.</li>
<li><strong>Overlap:</strong> begin basic vector ideas while you finish optimization, so the second half does not start cold.</li>
<li><strong>Second half:</strong> dot and cross products, then lines and planes. Keep two derivative questions in each study day.</li>
<li><strong>Final stretch:</strong> mixed review only. No new lessons in the last few days before the exam.</li></ol>"""),
            ("Making 3D vectors make sense on a screen", """<ul><li><strong>Use the room.</strong> The corner of a room is an x, y and z axis. Hold a pencil as a line and a sheet of paper as a plane, and act out "parallel", "intersecting" and "skew".</li>
<li><strong>Predict before you calculate.</strong> Ask whether two planes should meet, then use algebra to check.</li>
<li><strong>Use free 3D graphing tools</strong> to view your answer, but not to replace the written solution.</li>
<li><strong>Write a sentence at the end.</strong> "The line meets the plane at one point" shows that you know what your numbers mean.</li></ul>"""),
            ("Red flags, and what to do about them", """<ul><li><strong>You follow every video but cannot start a problem.</strong> Stop watching and redo one example from a blank page.</li>
<li><strong>Your derivatives are right but your answers are wrong.</strong> The gap is algebra. Spend three days on it now.</li>
<li><strong>You have reached the halfway date and have not seen a vector.</strong> Re-plan this week, not next.</li>
<li><strong>You are using a solver app to finish homework.</strong> The exam will be written without it.</li></ul>
<p>Ask early how and where the final is written. Since September 2026, a written exam is worth 25% of the mark in most Ontario Grade 11 and 12 math courses, and school boards generally have online students write it in person.</p>"""),
            ("What parents can do", """<ul><li>Look at the hours table together before registering. The calendar is the most common reason students fall behind.</li>
<li>If the program needs MCV4U, ask the university how it treats summer and online courses, and how late a final mark can arrive. Our <a href="/summer-school-online-credits-university-admission/">guide to summer and online credits</a> lists the questions.</li>
<li>Ask for the date when vectors will start, and check in that week.</li>
<li>Book a free assessment before the course begins. We check the MHF4U skills that calculus uses and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Can I take MCV4U online before finishing MHF4U?", "MHF4U must be completed before MCV4U or taken at the same time. Schools will ask for proof. Finishing MHF4U first is easier for most students, especially in a short course."),
            ("Is summer MCV4U too fast?", "It depends on the student's algebra and free time. A four-week course needs close to full-time hours. A student who was comfortable in MHF4U and has an open summer can manage it."),
            ("Which part of online MCV4U is hardest?", "Many students find 3D lines and planes hardest to learn from a screen, and optimization word problems hardest to start alone. Both get easier when someone watches you set up the first few."),
            ("How does tutoring fit with a self-paced course?", "We agree on a schedule, teach the lessons that are not clear, look at written solutions line by line, and review before each test. We do not complete assignments, and the credit comes from the school."),
        ],
        "related": [("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("Is MCV4U hard?", "Guide", "/is-mcv4u-hard/"), ("Online & summer MHF4U", "Guide", "/mhf4u-online-course-help/"), ("Online Math", "Ontario curriculum", "/online-math-tutor-ontario/"), ("Summer & online credits", "Guide", "/summer-school-online-credits-university-admission/")],
    },
    {
        "slug": "is-sbi4u-hard", "kind": "guide", "card": "Grade 12 Biology", "published": "2026-12-15",
        "title": "Is SBI4U Hard? Grade 12 Biology Explained for Parents & Students | QueensCoaching",
        "desc": "Is SBI4U (Grade 12 Biology) hard? Why memorizing is not enough, the hardest units, how much chemistry it uses, a worked molecular genetics question, and how to study for it. A guide for Ontario families.",
        "h1": "Is SBI4U hard? Grade 12 Biology explained",
        "sub": "A plain-English guide for Ontario parents and students: what surprises people about Grade 12 Biology, which units cause trouble, and how to study so it sticks.",
        "answer": "SBI4U is demanding because of the amount of detail and because tests ask students to explain and apply it, not just recall it. The math is light, but the first units use more chemistry than most students expect. Metabolic processes and molecular genetics are usually the toughest units. Students who review weekly and practise written answers tend to do well.",
        "sections": [
            ("What is SBI4U?", """<p>SBI4U is the Ontario Grade 12 Biology course, University Preparation. The prerequisite is Grade 11 University Biology (<a href="/sbi3u-biology-tutor-ottawa/">SBI3U</a>). Besides investigation skills, it has five strands:</p>
<ul><li><strong>Biochemistry</strong>: biological molecules, enzymes and cell membranes</li>
<li><strong>Metabolic Processes</strong>: cellular respiration and photosynthesis</li>
<li><strong>Molecular Genetics</strong>: DNA replication, protein synthesis, gene expression and biotechnology</li>
<li><strong>Homeostasis</strong>: how the nervous, endocrine, excretory and other systems keep the body in balance</li>
<li><strong>Population Dynamics</strong>: how populations grow, interact and are limited</li></ul>
<p>The <a href="/sbi4u-biology-tutor-ottawa/">SBI4U course page</a> shows how we coach each one.</p>"""),
            ("Three surprises in Grade 12 Biology", """<p><strong>1. It opens with chemistry.</strong> Biochemistry is about polarity, bonds and functional groups. SCH3U is not a prerequisite, so some students meet these ideas for the first time in week one.</p>
<p><strong>2. The scale shrinks.</strong> Grade 11 covered whole organisms and organ systems. Much of SBI4U happens inside a cell, with molecules you cannot picture from everyday life.</p>
<p><strong>3. "Know it" becomes "use it".</strong> A Grade 11 question may ask what insulin does. A Grade 12 question may describe a patient, show a graph of blood glucose, and ask what went wrong and why. Students who prepared with flash cards alone often leave the test saying they knew everything, and then get a mark that does not match.</p>"""),
            ("Which SBI4U units are hardest?", """<div class="table-wrap"><table class="compare"><thead><tr><th>Unit</th><th>Where students get stuck</th><th>A better way in</th></tr></thead><tbody>
<tr><td>Biochemistry</td><td>Recognizing functional groups; how enzymes are inhibited</td><td>Review bonding and polarity first</td></tr>
<tr><td>Metabolic Processes</td><td>Dozens of steps in respiration and photosynthesis</td><td>Track only carbon, energy carriers and location, then add detail</td></tr>
<tr><td>Molecular Genetics</td><td>Mixing up replication, transcription and translation</td><td>Work through real sequences by hand</td></tr>
<tr><td>Homeostasis</td><td>Feedback loops; nephron and nerve signal steps</td><td>Draw each loop as stimulus, sensor, response, result</td></tr>
<tr><td>Population Dynamics</td><td>Growth equations and data questions</td><td>Practise graph reading; it is the most math in the course</td></tr>
</tbody></table></div>
<p>Population dynamics is often seen as the easy one, so students rush it. It can be a good place to pick up marks.</p>"""),
            ("A typical SBI4U question, worked through", """<p>A template strand of DNA reads 3′-TAC CGT AAA ATT-5′. (a) What amino acids does it code for? (b) A mutation changes the second triplet from CGT to CAT. What happens to the protein?</p>
<ol><li><strong>Transcribe.</strong> Pair each base, using U in place of T: the mRNA is 5′-AUG GCA UUU UAA-3′.</li>
<li><strong>Translate with the codon table.</strong> AUG is methionine (start), GCA is alanine, UUU is phenylalanine, and UAA is stop. The product is Met-Ala-Phe.</li>
<li><strong>Apply the mutation.</strong> CAT is transcribed to GUA, which codes for valine. The product becomes Met-Val-Phe.</li>
<li><strong>Explain.</strong> One amino acid changed and the reading frame did not shift, so this is a missense mutation. The effect depends on where the amino acid sits. If it changes the protein's folding or its active site, the protein may not work properly.</li></ol>
<p>Steps 1 to 3 are a procedure that can be learned in an afternoon. Step 4 is where the higher marks are, and it only comes from practising explanations.</p>"""),
            ("Is SBI4U harder than SCH4U or SPH4U?", """<p>It is a different kind of hard. Chemistry and physics ask you to solve new problems with a few powerful ideas. Biology asks you to hold a large, connected body of knowledge and explain it clearly. A student who reads carefully and writes well may find biology the most comfortable of the three. A student who prefers calculations may find the opposite.</p>
<p>The workload also spreads differently. In physics you can sometimes recover by understanding one key idea. In biology, three weeks without review is a lot of catching up.</p>"""),
            ("How to study for SBI4U so it sticks", """<ul><li><strong>Draw, then check.</strong> Put your notes away, draw the process, then correct it in another colour. The colour shows you what to study.</li>
<li><strong>Use "because" and "so".</strong> "The membrane lets small nonpolar molecules through <em>because</em> its interior is nonpolar, <em>so</em> glucose needs a transport protein." Full-mark answers are built from these links.</li>
<li><strong>Review on a schedule.</strong> Look back after a day, a week and a month. Four short reviews beat one long evening.</li>
<li><strong>Connect the units.</strong> Enzymes return in respiration, proteins return in genetics, and membranes return in nerve signals.</li>
<li><strong>Practise with data.</strong> For any graph, state the trend, quote two numbers, then give the reason.</li></ul>"""),
            ("Warning signs to act on", """<ul><li>Beautiful notes, disappointing test marks</li>
<li>Written answers that are true but do not answer the question</li>
<li>Getting respiration and photosynthesis mixed up after the unit has ended</li>
<li>Avoiding anything that looks like chemistry</li></ul>"""),
            ("What parents can do", """<ul><li>Ask for a two-minute explanation at dinner: "How does your body turn food into energy?" Listen for a clear order of events.</li>
<li>Read one long answer from a returned test and the teacher's comment. It will tell you more than the mark.</li>
<li>If your teen did not take SCH3U, plan a short review of bonding and polarity before the course starts.</li>
<li>Check whether target programs need SBI4U. <a href="/grade-12-courses-for-university-ontario/">This guide to Grade 12 courses</a> shows where to look.</li>
<li>Book a free assessment. We check the Grade 11 biology and chemistry behind the course and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Do I need chemistry to take SBI4U?", "Chemistry is not an official prerequisite; SBI3U is. But basic Grade 11 chemistry ideas such as bonding and polarity make the biochemistry and metabolism units much easier."),
            ("What is the hardest unit in SBI4U?", "Many students say metabolic processes, because respiration and photosynthesis have many linked steps. Others find molecular genetics harder. Both improve quickly with drawing and step-by-step practice."),
            ("How much memorizing is there in SBI4U?", "A fair amount, but memorizing is only the first step. Tests also ask students to explain, compare and apply ideas to new situations, so practise written answers as well as terms."),
            ("Is SBI4U harder than SBI3U?", "Most students find it harder because it goes deeper into molecules and expects fuller explanations. Good Grade 11 habits, especially regular review, carry over well."),
        ],
        "related": [("SBI4U", "Grade 12 Biology", "/sbi4u-biology-tutor-ottawa/"), ("SBI3U", "Grade 11 Biology", "/sbi3u-biology-tutor-ottawa/"), ("Online Biology", "Ontario curriculum", "/online-biology-tutor-ontario/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("January exams", "Guide", "/how-to-prepare-for-january-exams/")],
    },
    {
        "slug": "mpm2d-vs-mfm2p", "kind": "guide", "card": "Choosing Grade 10 math", "published": "2026-12-15",
        "title": "MPM2D vs MFM2P: Which Grade 10 Math Should Your Teen Take? | QueensCoaching",
        "desc": "MPM2D (academic) vs MFM2P (applied) compared: topics, level of algebra, the same question in both courses, where each one leads in Grade 11 and 12, and how to decide after Grade 9 Math.",
        "h1": "MPM2D vs MFM2P: which Grade 10 math?",
        "sub": "A calm, practical comparison for families filling in Grade 10 course selections: what is different, which doors each course opens, and how to choose.",
        "answer": "MPM2D is the academic Grade 10 math course and the usual route to MCR3U and Grade 12 university math. MFM2P is the applied course, with less abstract algebra, and usually leads to college math or to MCF3M. If your teen may want engineering, science, computer science or most business programs, MPM2D keeps those options open. If not, the better course is the one where your teen can learn solidly.",
        "sections": [
            ("MPM2D and MFM2P side by side", """<div class="table-wrap"><table class="compare"><thead><tr><th></th><th>MPM2D · Academic</th><th>MFM2P · Applied</th></tr></thead><tbody>
<tr><td><strong>Full name</strong></td><td>Principles of Mathematics</td><td>Foundations of Mathematics</td></tr>
<tr><td><strong>Taken after</strong></td><td>MTH1W</td><td>MTH1W</td></tr>
<tr><td><strong>Quadratics</strong></td><td>Graphs, factoring, completing the square and the quadratic formula</td><td>Graphs, expanding and factoring simple expressions, reading information from a parabola</td></tr>
<tr><td><strong>Lines</strong></td><td>Linear systems plus analytic geometry: distance, midpoint, circles and proofs about shapes</td><td>Graphing lines, equations of lines, and linear systems in real situations</td></tr>
<tr><td><strong>Trigonometry</strong></td><td>Right triangles, plus the sine and cosine laws in acute triangles</td><td>Similar and right triangles, plus measurement with metric and imperial units</td></tr>
<tr><td><strong>Style</strong></td><td>More abstract; more "show why"</td><td>More hands-on; more "solve this situation"</td></tr>
<tr><td><strong>Usual next course</strong></td><td>MCR3U or MCF3M</td><td>MBF3C or MCF3M</td></tr>
</tbody></table></div>
<p>Both are full Grade 10 math credits and both count toward the Ontario diploma. MFM2P is not a "fail" option. It is a different course with a different purpose.</p>"""),
            ("The same idea in both courses", """<p>The fastest way to feel the difference is to see one situation at both levels: a ball thrown into the air.</p>
<p><strong>An MFM2P-style question.</strong> The height of a ball in metres after t seconds is h = −5t<sup>2</sup> + 20t. Make a table, graph it, and find the greatest height and when the ball lands.</p>
<div class="table-wrap"><table class="compare"><thead><tr><th>t (s)</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th></tr></thead><tbody><tr><td>h (m)</td><td>0</td><td>15</td><td>20</td><td>15</td><td>0</td></tr></tbody></table></div>
<p>From the table and graph, the greatest height is 20 m at 2 seconds, and the ball lands at 4 seconds.</p>
<p><strong>An MPM2D-style question.</strong> The height is h = −5t<sup>2</sup> + 20t + 1. Find the greatest height algebraically.</p>
<ol><li>Factor −5 from the first two terms: h = −5(t<sup>2</sup> − 4t) + 1.</li>
<li>Complete the square: h = −5(t<sup>2</sup> − 4t + 4 − 4) + 1.</li>
<li>Simplify: h = −5(t − 2)<sup>2</sup> + 20 + 1 = −5(t − 2)<sup>2</sup> + 21.</li>
<li>The greatest height is 21 m, at 2 seconds.</li></ol>
<p>The idea is the same. MPM2D asks for symbols and a method that works every time. That is the skill Grade 11 Functions builds on.</p>"""),
            ("Where does each course lead?", """<ul><li><strong>MPM2D → MCR3U → MHF4U → MCV4U.</strong> This is the route for engineering, math, physical science, computer science and many business programs.</li>
<li><strong>MPM2D or MFM2P → MCF3M → MDM4U or a college math course.</strong> MCF3M is a university/college course. It can lead to <a href="/mdm4u-data-management-tutor-ottawa/">MDM4U</a>, but it does not lead directly to MHF4U in the usual pathway.</li>
<li><strong>MFM2P → MBF3C → MAP4C.</strong> This is a common route to college programs and many apprenticeships.</li></ul>
<p>Requirements belong to each program, so look up two or three your teen finds interesting before deciding. Our guide to <a href="/grade-12-courses-for-university-ontario/">Grade 12 courses for university</a> explains how.</p>"""),
            ("How to decide: five questions", """<ol><li><strong>What might your teen want to study?</strong> If the answer is "no idea", MPM2D leaves the most routes open, as long as it is realistic with support.</li>
<li><strong>How did Grade 9 algebra go?</strong> Look past the overall mark. Solving equations and working with lines matter more here than the data or financial literacy units.</li>
<li><strong>Was the Grade 9 mark about understanding or about effort?</strong> Missing homework and missing skills need different solutions.</li>
<li><strong>What does the Grade 9 teacher recommend, and why?</strong> Ask which specific skills led to the recommendation.</li>
<li><strong>What support will be in place?</strong> A student who starts MPM2D with a plan for weak skills is in a different position from one who starts and hopes.</li></ol>"""),
            ("Can you switch later?", """<p>Moving from MPM2D to MFM2P is usually the simpler direction, and many schools allow it early in the semester. Going from MFM2P to the MCR3U route is harder, because MCR3U expects MPM2D. Some schools offer a transfer course or ask the student to complete MPM2D. The choices and deadlines are set locally, so speak with the guidance counsellor before the semester starts.</p>
<p>If your teen is on the edge, the summer before Grade 10 is a good time to rebuild Grade 9 algebra. It is also much easier than changing pathways in Grade 11.</p>"""),
            ("Skills to check before Grade 10", """<p>Ask your teen to try these. They should be comfortable for MPM2D and are useful for MFM2P:</p>
<ul><li>Solve 3(x − 2) = x + 8. <em>Answer: 3x − 6 = x + 8, so 2x = 14 and x = 7.</em></li>
<li>Find the slope of the line through (1, 2) and (4, 11). <em>Answer: (11 − 2) ÷ (4 − 1) = 3.</em></li>
<li>Expand 2x(x + 5). <em>Answer: 2x<sup>2</sup> + 10x.</em></li>
<li>Calculate −3 − (−8) + 2. <em>Answer: 7.</em></li></ul>
<p>One slip is nothing to worry about. Not knowing how to begin on two or more tells you exactly what to review.</p>"""),
            ("What parents can do", """<ul><li>Keep the tone neutral. Teens often hear "applied" as a judgment, and that makes an honest talk harder.</li>
<li>Book a short meeting with the guidance counsellor before course selection closes, with the programs your teen is curious about in hand.</li>
<li>Choose the course and the support together, not one without the other.</li>
<li>Not sure? A free assessment checks the Grade 9 skills behind both courses. You get a written plan within 24 hours, which you can bring to the guidance meeting.</li></ul>"""),
        ],
        "faq": [
            ("Is MFM2P easier than MPM2D?", "It has less abstract algebra and more practical problems, so many students find it more manageable. It is still a full Grade 10 math course, and it goes better with solid Grade 9 skills."),
            ("Can you go to university after MFM2P?", "Yes, for some programs. A student can go from MFM2P to MCF3M and then to MDM4U, which some university programs accept. Programs that need MHF4U or MCV4U usually call for MPM2D and MCR3U first."),
            ("What Grade 9 mark do you need for MPM2D?", "Ontario does not set a minimum mark beyond passing the prerequisite, MTH1W. Schools make recommendations. Strong algebra is a better guide than any single number."),
            ("Do you tutor both MPM2D and MFM2P?", "Yes. We coach both 1-on-1, in person in Ottawa or live online, and we can help your teen prepare in the summer before Grade 10."),
        ],
        "related": [("MPM2D", "Grade 10 Math", "/mpm2d-math-tutor-ottawa/"), ("MFM2P", "Grade 10 Applied Math", "/mfm2p-grade-10-applied-math-tutor-ottawa/"), ("MTH1W", "Grade 9 Math", "/mth1w-grade-9-math-tutor-ottawa/"), ("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("EQAO Grade 9 Math", "Guide", "/how-to-prepare-for-eqao-grade-9-math/")],
    },
    {
        "slug": "online-tutor-markham", "kind": "hub", "online": True, "card": "Markham students, online",
        "eyebrow": "Online tutoring for Markham students", "service": "Math and science tutoring", "crumb": ("Areas", "/areas/"), "active": "Areas",
        "title": "Online Math & Science Tutor for Markham Students: Grade 9–12, AP & Contests | QueensCoaching",
        "desc": "Live 1-on-1 online Math and Science tutoring for Markham high school students: working ahead, MHF4U and MCV4U, AP and IB, and Waterloo math contest practice. Online only, by video. Book a free assessment.",
        "h1": "Online Math &amp; Science tutor for Markham students",
        "sub": "Live 1-on-1 coaching by video for Grade 9–12 students in Markham, whether they are working ahead, adding AP, or shoring up one course. Sessions are online only.",
        "answer": "QueensCoaching works with Markham high school students online, live and 1-on-1 by video with a shared whiteboard. We help students who are moving ahead in math, taking AP or IB, preparing for Waterloo math contests, or getting a Grade 11 or 12 course back on track. There are no in-person sessions in Markham; our in-person coaching is in Ottawa.",
        "sections": [
            ("Thinking about taking a course early?", """<p>Many families wonder whether a strong student should finish a math or science credit ahead of schedule, often in the summer. It can free up Grade 12. It can also move a small weakness into a harder course. Before you decide, look for these signs:</p>
<div class="table-wrap"><table class="compare"><thead><tr><th>Ready to move ahead</th><th>Better to go deeper first</th></tr></thead><tbody>
<tr><td>Can explain why a method works</td><td>Follows steps, but freezes when the question looks different</td></tr>
<tr><td>Makes few algebra slips under time</td><td>Good marks, but many "silly mistakes"</td></tr>
<tr><td>Has free weeks and wants to do it</td><td>The idea belongs to the parents or to friends</td></tr>
<tr><td>Knows which later course the space is for</td><td>No plan for the freed-up period</td></tr>
</tbody></table></div>
<p>In the free assessment we give an honest opinion, and sometimes it is "not yet".</p>"""),
            ("Contest problems, and why they help in class", """<p>Students who enjoy math often write the University of Waterloo contests, from Pascal and Cayley up to Euclid. Contest practice trains flexible thinking that regular homework rarely asks for. Here is a problem we wrote in that spirit: find all pairs of positive integers x and y with x<sup>2</sup> − y<sup>2</sup> = 45.</p>
<ol><li>Factor: (x − y)(x + y) = 45.</li>
<li>List the factor pairs of 45, smaller number first: 1 × 45, 3 × 15, 5 × 9.</li>
<li>Solve each pair. x − y = 1 and x + y = 45 gives x = 23, y = 22. The next gives x = 9, y = 6. The last gives x = 7, y = 2.</li>
<li>Check: 529 − 484 = 45, 81 − 36 = 45 and 49 − 4 = 45. There are <strong>three pairs</strong>.</li></ol>
<p>The only tool is the difference of squares from <a href="/mpm2d-math-tutor-ottawa/">Grade 10 math</a>. The skill is noticing that it applies. QueensCoaching is not affiliated with the University of Waterloo.</p>"""),
            ("Courses we coach for Markham students", """<p>We teach by Ontario course code. These combinations suit students considering computer science, engineering, math or business:</p>
<ul><li><strong>The math sequence:</strong> <a href="/mcr3u-functions-tutor-ottawa/">MCR3U</a>, then <a href="/mhf4u-advanced-functions-tutor-ottawa/">MHF4U</a>, then <a href="/mcv4u-calculus-vectors-tutor-ottawa/">MCV4U</a>, including students who take two in one year.</li>
<li><strong>Math plus data:</strong> MCV4U with <a href="/mdm4u-data-management-tutor-ottawa/">MDM4U</a>, for students looking at business, economics or statistics.</li>
<li><strong>Physics with calculus:</strong> <a href="/sph4u-physics-tutor-ottawa/">SPH4U</a> alongside MCV4U, where the vectors overlap but arrive at different times.</li>
<li><strong>Chemistry:</strong> <a href="/sch3u-chemistry-tutor-ottawa/">SCH3U</a> and <a href="/sch4u-chemistry-tutor-ottawa/">SCH4U</a>, often to keep science and engineering options open.</li></ul>"""),
            ("AP and IB alongside Ontario courses", """<p>Some York Region secondary schools offer AP courses or the IB Diploma Programme, and some students prepare for an AP exam on their own. The main challenge is two sets of expectations. AP Calculus BC, for example, includes series and other topics that are not in MCV4U, while MCV4U includes lines and planes in 3D space, which AP Calculus does not. We map the two lists side by side, so that nothing is taught twice and nothing is missed. We coach AP Calculus, Chemistry, Physics and Biology, and IB Math and sciences at SL and HL. More on our <a href="/exam-prep/">exam prep page</a>.</p>"""),
            ("School boards in Markham", """<p>English public high schools in Markham are part of the York Region District School Board (YRDSB), and English Catholic high schools are part of the York Catholic District School Board (YCDSB). Both teach the Ontario curriculum. Timetables, AP and IB offerings and exam schedules depend on the school, so we ask for your teen's course outlines at the start.</p>
<p>QueensCoaching is an independent tutoring service based in Ottawa. We are not affiliated with YRDSB, YCDSB or any school, and we have no office or tutors located in Markham.</p>"""),
            ("How we run sessions at a distance", """<ul><li><strong>One coach, one student</strong>, on a live video call with a whiteboard both can write on.</li>
<li><strong>Work sent ahead.</strong> Students share a photo of the questions that stumped them, so the session starts on the hard part.</li>
<li><strong>Two lanes in one hour.</strong> For a student who is ahead, part of the time goes to the school course and part to enrichment.</li>
<li><strong>Digital notes and shipped stationery</strong>, plus a monthly progress note so parents can see what was covered.</li></ul>"""),
            ("What parents can do", """<ul><li>Separate speed from depth. Ask your teen to explain last month's topic. If it is gone, going faster is not the answer.</li>
<li>List every commitment for the semester, including contests, music and volunteering, before adding a course.</li>
<li>Ask the guidance counsellor how an early or summer credit will appear on the transcript. Then read <a href="/summer-school-online-credits-university-admission/">how universities treat those credits</a>.</li>
<li>Book a free online assessment and get a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Do you have a tutoring centre in Markham?", "No. Sessions for Markham students are online only, live and 1-on-1 by video. In-person coaching is offered in Ottawa."),
            ("Can you help a student who is already doing well?", "Yes. A student does not have to be struggling. We also help with AP, Waterloo contests and getting ready for a harder course. We still check foundations first."),
            ("Can my teen finish MHF4U early with your help?", "We can tutor alongside a course taken early, but the credit and the permission to enrol come from the school. We will tell you honestly if we think more preparation is needed first."),
            ("Do you tutor Grade 9 and 10 students too?", "Yes. We coach Grade 9 Math and Science and Grade 10 Math and Science online, and that is often the best time to build strong algebra."),
        ],
        "related": [("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("Online Math", "Ontario curriculum", "/online-math-tutor-ontario/"), ("AP tutoring", "Online", "/ap-tutor-online/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/")],
    },
    {
        "slug": "online-tutor-mississauga", "kind": "hub", "online": True, "card": "Mississauga students, online",
        "eyebrow": "Online tutoring for Mississauga students", "service": "Math and science tutoring", "crumb": ("Areas", "/areas/"), "active": "Areas",
        "title": "Online Math & Science Tutor for Mississauga Students: Grade 9–12 | QueensCoaching",
        "desc": "Live 1-on-1 online Math, Biology, Chemistry and Physics tutoring for Mississauga high school students, including teens new to the Ontario system and Grade 12 science course loads. Online only. Book a free assessment.",
        "h1": "Online Math &amp; Science tutor for Mississauga students",
        "sub": "Live 1-on-1 coaching by video for Mississauga families: three-science timetables, teens who are new to Ontario schools, and students keeping both college and university open. Online only.",
        "answer": "QueensCoaching tutors Mississauga students in Grade 9–12 Math, Biology, Chemistry and Physics online, live and 1-on-1 by video. We can help a student manage a heavy Grade 12 science year, or adjust from another province's or country's curriculum. We have no location in Mississauga; in-person sessions are offered only in Ottawa.",
        "sections": [
            ("New to Ontario high school? What may feel different", """<p>A teen who has moved from another province or country may know the content well and still lose marks, because the system works differently. These are the points worth explaining early:</p>
<div class="table-wrap"><table class="compare"><thead><tr><th>In Ontario</th><th>Why it matters</th></tr></thead><tbody>
<tr><td>Work during the term is most of the mark</td><td>In Grade 11 and 12, 65% comes from classroom work through the course. A strong final exam alone will not carry the mark.</td></tr>
<tr><td>Attendance and participation count</td><td>Since September 2026 they are worth 15% in Grades 9 and 10, and 10% in Grades 11 and 12. Excused absences do not lower the mark.</td></tr>
<tr><td>Marks cover more than right answers</td><td>Teachers assess knowledge, thinking, communication and application. Correct answers without clear steps can lose marks.</td></tr>
<tr><td>Courses are chosen by code</td><td>The last letter matters. SCH4U and SCH4C are both Grade 12 chemistry, but they lead to different programs.</td></tr>
</tbody></table></div>
<p>The mark breakdown comes from <a href="https://www.ontario.ca/page/growing-success-assessment-evaluation-and-reporting-ontario-schools-kindergarten-grade-12" target="_blank" rel="noopener">Ontario's assessment policy</a>. The school decides which courses a new student is placed in. We can compare what your teen has already covered, including in GCSE, CBSE or IB, with the Ontario course and fill in only what is missing.</p>"""),
            ("Planning a three-science Grade 12", """<p>Students considering health sciences, life sciences or nursing often take <a href="/sbi4u-biology-tutor-ottawa/">SBI4U</a>, <a href="/sch4u-chemistry-tutor-ottawa/">SCH4U</a> and sometimes <a href="/sph4u-physics-tutor-ottawa/">SPH4U</a>, plus math and English. The order can make the year easier:</p>
<ul><li><strong>Chemistry before or with biology</strong> helps, because SBI4U starts with biochemistry.</li>
<li><strong>Do not stack the calculations.</strong> SCH4U, SPH4U and MCV4U in one semester means three courses of multi-step problems at once. Swapping one for biology or English spreads the load.</li>
<li><strong>Look at test weeks, not just courses.</strong> We build one calendar from all the course outlines, then place sessions before the crowded weeks.</li></ul>
<p>Check each program before dropping a science. Some need all three, and many do not. <a href="/is-sbi4u-hard/">Is SBI4U hard?</a> and <a href="/is-sph4u-hard/">Is SPH4U hard?</a> explain what to expect.</p>"""),
            ("Keeping college and university both open", """<p>Plenty of teens have not decided by Grade 11, and that is normal. Course type is where doors quietly close, so it helps to know the pairs:</p>
<ul><li><strong>Grade 10 math:</strong> <a href="/mpm2d-vs-mfm2p/">MPM2D or MFM2P</a> sets up the Grade 11 options.</li>
<li><strong>Grade 11 biology:</strong> <a href="/sbi3u-biology-tutor-ottawa/">SBI3U</a> leads to SBI4U. <a href="/sbi3c-college-biology-tutor-ottawa/">SBI3C</a> suits many college health programs, but does not lead to SBI4U.</li>
<li><strong>Grade 12 chemistry:</strong> <a href="/sch4c-college-chemistry-tutor-ottawa/">SCH4C</a> does not need Grade 11 Chemistry, which helps students who choose a college health program late.</li></ul>
<p>We coach both the U and C versions. The aim is a solid mark in the right course, not the hardest course on paper.</p>"""),
            ("What a first month can look like", """<ol><li><strong>Week 0: free assessment</strong> by video. We check the skills behind the current course and send a written plan within 24 hours.</li>
<li><strong>Week 1: the most urgent gap</strong>, usually the one that affects the next test.</li>
<li><strong>Weeks 2 and 3: current unit plus repair work.</strong> Your teen solves problems on the shared whiteboard while the coach watches each step. We fix the basics while we cover the curriculum.</li>
<li><strong>Week 4: a practice test</strong>, then a progress note to parents on what improved and what is next.</li></ol>
<p>Digital notes come with every unit, and stationery is mailed to your home. For a teen with a long bus ride or a part-time job, no travel is a real advantage. Evening and weekend times are in the same time zone as our Ottawa base.</p>"""),
            ("Local boards, same curriculum", """<p>Most English-language public high schools in Mississauga belong to the Peel District School Board (PDSB), and the Catholic high schools to the Dufferin-Peel Catholic District School Board (DPCDSB). Regional programs mean that a student may attend a school far from home, with classmates on a different schedule. We work from your teen's own course outline and test dates.</p>
<p>We are an independent tutoring service with no affiliation to PDSB, DPCDSB or any school, and no office in Mississauga.</p>"""),
            ("What parents can do", """<ul><li>If your teen is new to Ontario, ask the school for each course outline and read the section on how marks are calculated.</li>
<li>Draw the Grade 11 and 12 courses on one page, and write next to each one what it leads to.</li>
<li>Ask which week of the term looks worst. Help is most useful two weeks before it.</li>
<li>Bring old report cards or course outlines to the free assessment, from any country. They help us avoid reteaching what your teen already knows.</li></ul>"""),
        ],
        "faq": [
            ("Can we meet a tutor in person in Mississauga?", "No. We teach Mississauga students online only, by live 1-on-1 video. We offer in-person sessions only in Ottawa."),
            ("My teen studied in another country. Where do you start?", "With the free assessment. We compare what your teen already knows with the Ontario course, then teach only the missing topics and the expected way of showing work."),
            ("Can you help with two or three sciences at once?", "Yes. We coach Biology, Chemistry and Physics, as well as Math, and can plan sessions across courses so the busiest weeks are covered."),
            ("Do you help with college-level courses such as SCH4C and SBI3C?", "Yes. We coach college preparation courses as well as university preparation courses, with the same 1-on-1 attention and personalized notes."),
        ],
        "related": [("SBI4U", "Grade 12 Biology", "/sbi4u-biology-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("Online Biology", "Ontario curriculum", "/online-biology-tutor-ontario/"), ("Grade 12 courses", "Guide", "/grade-12-courses-for-university-ontario/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/")],
    },
    {
        "slug": "how-to-prepare-for-eqao-grade-9-math", "kind": "guide", "card": "Grade 9 EQAO", "published": "2026-12-15",
        "title": "How to Prepare for the EQAO Grade 9 Math Assessment (2026–27) | QueensCoaching",
        "desc": "How to prepare for the EQAO Grade 9 Math assessment in 2026–27: it now counts for 20% of the MTH1W mark. Dates, format, calculator rules, a three-week plan, and worked practice questions.",
        "h1": "How to prepare for the EQAO Grade 9 Math assessment",
        "sub": "What changed for 2026–27, what the test looks like, and a three-week plan that uses EQAO's own free practice material.",
        "answer": "The EQAO Grade 9 Math assessment now counts for 20% of the MTH1W final mark, starting in the 2026–27 school year. It is an online, computer-adaptive test with two sessions of about 60 minutes each. The best preparation is three weeks of short, mixed practice across all the Grade 9 strands, plus at least one run through EQAO's free sample test so the format is familiar.",
        "sections": [
            ("What changed this year, and why it matters", """<p>In earlier years, schools had some choice in how much the assessment counted. From 2026–27, Ontario sets it at <strong>20% of the final mark</strong>, and it takes the place of the written final exam in MTH1W. You can read this in the province's <a href="https://www.ontario.ca/page/growing-success-assessment-evaluation-and-reporting-ontario-schools-kindergarten-grade-12" target="_blank" rel="noopener">Growing Success update</a>.</p>
<p>To see what 20% means, imagine two students with the same marks in everything else. One earns the equivalent of 60 on the assessment and the other 80. The difference in their final marks is 20 × 0.20 = <strong>4 points</strong>. That is worth preparing for, and it is also no reason to panic: 80% of the mark comes from the rest of the course.</p>"""),
            ("When is it, and what is the format?", """<p>For 2026–27, EQAO lists two windows: <strong>January 12 to February 5, 2027</strong>, and <strong>June 8 to June 30, 2027</strong>. The school picks the exact days, so ask the math teacher. Here is the format, according to <a href="https://www.eqao.com/the-assessments/grade-9-math/" target="_blank" rel="noopener">EQAO</a>:</p>
<div class="table-wrap"><table class="compare"><thead><tr><th>Feature</th><th>Details</th></tr></thead><tbody>
<tr><td><strong>Sessions</strong></td><td>Two, about 60 minutes each, on the same day or on different days</td></tr>
<tr><td><strong>Questions</strong></td><td>54 in total: 50 that count and 4 that EQAO is trying out</td></tr>
<tr><td><strong>Question types</strong></td><td>Single selection, multiple selection, drag and drop, and drop-down menus</td></tr>
<tr><td><strong>Adaptive</strong></td><td>The test adjusts to the student as it goes</td></tr>
<tr><td><strong>Tools</strong></td><td>An on-screen calculator and formula sheet; students may also use their own scientific or graphing calculator, and paper for rough work</td></tr>
<tr><td><strong>Topics</strong></td><td>Number, Algebra, Data, Geometry and Measurement, Financial Literacy</td></tr>
</tbody></table></div>
<p>Because the test adapts, harder questions can be a good sign. Tell your teen this before test day, so that a tough second half does not shake them.</p>"""),
            ("A three-week plan", """<ol><li><strong>Day 1: take stock.</strong> Do the first half of EQAO's free sample test. Sort the misses by strand.</li>
<li><strong>Rest of week 1: algebra and number.</strong> Work on equations, lines, powers, fractions and percentages. These skills also appear inside the other strands.</li>
<li><strong>Week 2: the other strands.</strong> Spend about two days each on geometry and measurement, data, and financial literacy. Include words your teen may have forgotten, such as <em>correlation</em>, <em>interest</em> and <em>depreciation</em>.</li>
<li><strong>Week 3: mixed and timed.</strong> Use EQAO's released questions, mixing the strands. Do the rest of the sample test on a computer, with the on-screen tools.</li>
<li><strong>Day before: light review.</strong> Look over your mistake list, charge the laptop if the school asks for it, and sleep.</li></ol>
<p>Twenty-five to thirty minutes a day is enough. The sample test and released questions from recent years are free on the EQAO page linked above.</p>"""),
            ("Two practice questions, worked through", """<p><strong>Question 1 (algebra).</strong> Tank A holds 120 L of water and drains at 5 L per minute. Tank B holds 30 L and fills at 4 L per minute. After how many minutes do they hold the same amount?</p>
<ol><li>Write each amount after t minutes: A = 120 − 5t and B = 30 + 4t.</li>
<li>Set them equal: 120 − 5t = 30 + 4t.</li>
<li>Solve: 90 = 9t, so t = <strong>10 minutes</strong>.</li>
<li>Check: A = 120 − 50 = 70 L and B = 30 + 40 = 70 L. ✓</li></ol>
<p><strong>Question 2 (number).</strong> Drag these into order from least to greatest: 40%, 2<sup>−2</sup>, 3/8.</p>
<ol><li>Turn them all into decimals: 40% = 0.4, 2<sup>−2</sup> = 1/4 = 0.25, and 3/8 = 0.375.</li>
<li>The order is <strong>2<sup>−2</sup>, 3/8, 40%</strong>.</li></ol>
<p>The common mistake in question 2 is thinking that 2<sup>−2</sup> is a negative number. If that happened, our <a href="/exponent-laws-guide/">exponent laws guide</a> explains negative exponents.</p>"""),
            ("Habits for an on-screen test", """<ul><li><strong>Use paper anyway.</strong> Write the equation down before choosing an answer. Most errors happen in the head.</li>
<li><strong>Read "select all that apply" twice.</strong> More than one answer may be needed.</li>
<li><strong>Estimate first.</strong> A rough answer helps you spot a wrong calculator entry.</li>
<li><strong>Learn the tools early.</strong> The sample test is the place to find the calculator and formula sheet, not the real test.</li>
<li><strong>Do not stop on one question.</strong> Make your best choice and keep moving.</li></ul>"""),
            ("Common preparation mistakes", """<ul><li><strong>Only redoing this month's unit.</strong> The assessment covers the whole course, including topics from the first weeks.</li>
<li><strong>Skipping data and financial literacy</strong> because they feel easy. Their word problems catch many students.</li>
<li><strong>Practising only on paper.</strong> Drag-and-drop and drop-down questions feel different.</li>
<li><strong>Treating it as a pass-or-fail event.</strong> Results are reported in levels 1 to 4, and Level 3 is the provincial standard. It is one part of the mark.</li></ul>"""),
            ("What parents can do", """<ul><li>Email the math teacher now and ask two things: the test dates, and how the EQAO result is turned into the 20%.</li>
<li>Try a few sample questions yourself. It starts a better conversation than "Did you study?"</li>
<li>Avoid booking trips or appointments in the testing window, and tell the school early about any conflict.</li>
<li>If your teen has a support plan (IEP) or is learning English, ask which accommodations will be in place and practise with them.</li>
<li>If the same Grade 7 or 8 skills keep causing errors, get help before the window opens. Our <a href="/mth1w-grade-9-math-tutor-ottawa/">MTH1W coaching</a> includes EQAO practice, and the free assessment shows where to start.</li></ul>
<p><em>Dates and rules were checked in December 2026. EQAO and your teen's school have the final word. QueensCoaching is not affiliated with EQAO.</em></p>"""),
        ],
        "faq": [
            ("How much is EQAO worth in Grade 9 math?", "Starting in the 2026–27 school year, it is worth 20% of the final MTH1W mark, according to the Ontario government's assessment policy."),
            ("Can you use a calculator on the Grade 9 EQAO?", "Yes. There is an on-screen calculator, and students may also use their own scientific or graphing calculator. A formula sheet is provided in the test."),
            ("Can a student skip or be exempted from Grade 9 EQAO?", "EQAO's administration guide says there are no deferrals or exemptions for the Grade 9 math assessment. If your teen is ill or has a conflict, contact the school, which can arrange another day within the window."),
            ("Is there a separate final exam for MTH1W?", "Ontario's policy says the EQAO assessment counts as the written exam for MTH1W. Ask your teen's teacher whether any other end-of-course tasks are planned."),
        ],
        "related": [("MTH1W", "Grade 9 Math", "/mth1w-grade-9-math-tutor-ottawa/"), ("MPM2D vs MFM2P", "Guide", "/mpm2d-vs-mfm2p/"), ("Exponent laws", "Guide", "/exponent-laws-guide/"), ("Exam Prep", "EQAO & finals", "/exam-prep/"), ("SNC1W", "Grade 9 Science", "/snc1w-grade-9-science-tutor-ottawa/")],
    },
    {
        "slug": "summer-school-online-credits-university-admission", "kind": "guide", "card": "Summer & online credits", "published": "2026-12-15",
        "title": "Do Summer School or Online Credits Affect University Admission in Ontario? | QueensCoaching",
        "desc": "Does a summer school, night school or online credit hurt university admission in Ontario? What McMaster and Waterloo Engineering say, how repeated courses work, the deadline that catches students out, and what to ask.",
        "h1": "Does summer school or an online credit affect university admission in Ontario?",
        "sub": "What official university pages say about summer, night and online courses, why timing matters more than format, and the questions to ask before you register.",
        "answer": "Usually not in itself. A Grade 12 U or M credit from a Ministry-approved school generally counts whether it was earned in day school, summer school or online, and several Ontario universities say so directly. What can matter is timing, repeated courses and how the mark is reported. Policies differ and can change each year, so confirm with each university and your guidance counsellor before registering.",
        "sections": [
            ("What universities say officially", """<p>Here are two published examples, checked in December 2026 for students applying for fall 2027:</p>
<ul><li><strong>McMaster University</strong> says that courses from Ministry-accredited institutions, such as summer, night and online courses, may be used for admission without penalty. But summer courses taken immediately before September entry cannot be used. See <a href="https://future.mcmaster.ca/apply/pre-application/ontario-high-school/" target="_blank" rel="noopener">McMaster's page for Ontario high school students</a>.</li>
<li><strong>University of Waterloo, Faculty of Engineering</strong> says it accepts summer, night, online and private school courses from accredited schools, and does not penalize students for taking courses outside their regular day school. See its <a href="https://uwaterloo.ca/engineering/future-students/applying/admissions-frequently-asked-questions" target="_blank" rel="noopener">admissions FAQ</a>.</li></ul>
<p>These are examples, not a promise about other schools, or even other programs at the same university. Older advice, including from friends and siblings, may describe rules that have since changed.</p>"""),
            ("Timing is what catches students out", """<p>The format of the course rarely causes trouble. The end date can. Compare two students who take the same required course:</p>
<div class="table-wrap"><table class="compare"><thead><tr><th></th><th>Summer after Grade 11</th><th>Summer after Grade 12</th></tr></thead><tbody>
<tr><td><strong>When the mark is ready</strong></td><td>Before the student applies</td><td>After most offers have been made and conditions are due</td></tr>
<tr><td><strong>Can it help the application?</strong></td><td>Generally yes</td><td>Often no, or only for some universities</td></tr>
<tr><td><strong>Main risk</strong></td><td>A demanding course squeezed into a few weeks</td><td>Not meeting the conditions of an offer</td></tr>
</tbody></table></div>
<p>McMaster, for example, does not include courses completed after June 30 in the admission average for that fall. Self-paced online courses have a similar trap. "Finish any time" is not the same as "finish in time". Work backwards from the university's date, and leave a few weeks for the school to submit the mark.</p>"""),
            ("What if it is a repeated course?", """<p>Taking a course for the first time online is one question. Retaking it for a better mark is another. Some universities use the highest mark, some limit how many repeats they accept without an explanation, and others look at the whole record. From the same two pages:</p>
<ul><li>McMaster uses the highest mark when a student has repeated up to two courses, and may ask for a letter of explanation beyond that.</li>
<li>Waterloo Engineering uses the highest mark, with no repeat penalty.</li></ul>
<p>Also remember the transcript. Ontario schools record Grade 11 and 12 attempts, so a university can normally see both marks. If a repeat was needed because of illness or a family situation, ask each university whether it has a form for special circumstances.</p>"""),
            ("Is the mark worth as much? A fair look at the trade-off", """<p>An approved credit is a real credit. The better question is whether it helps the student after admission. A high mark in a required course with shaky understanding shows up quickly in first-year calculus or chemistry.</p>
<p><strong>Good reasons to choose summer or online:</strong></p>
<ul><li>The home school does not offer the course, or it conflicts with another one</li>
<li>It spreads out a Grade 12 year with several math-heavy courses</li>
<li>The student has time to do it properly</li></ul>
<p><strong>Weaker reasons:</strong></p>
<ul><li>Hoping that it will be easier. The curriculum is the same, and Ontario now has tighter rules for exams.</li>
<li>Avoiding a particular teacher, without a plan for learning more independently</li>
<li>Fitting in a required course during a summer that is already full</li></ul>
<p>We wrote separate guides on keeping up with online <a href="/mhf4u-online-course-help/">MHF4U</a>, <a href="/mcv4u-online-course-help/">MCV4U</a> and <a href="/sch4u-online-course-help/">SCH4U</a>.</p>"""),
            ("Seven questions to ask before you register", """<ol><li><strong>Is the school authorized to grant Ontario credits?</strong> Ontario publishes a list of private schools that can, and your guidance counsellor can check it.</li>
<li><strong>Is it the exact course the program asks for?</strong> MHF4U, not a similar-sounding alternative.</li>
<li><strong>What is the last realistic finish date?</strong> Not the best case.</li>
<li><strong>Who sends the mark, to whom, and when?</strong> Credits earned elsewhere usually need to reach the home school and the application centre (OUAC).</li>
<li><strong>Will the university see that the course is in progress?</strong> Some ask for proof of registration.</li>
<li><strong>How and where is the final exam written?</strong></li>
<li><strong>What is the deadline to drop it</strong> without it appearing on the transcript?</li></ol>
<p>Get the answers in writing where you can, and save the emails.</p>"""),
            ("Where to check the rules", """<ul><li><strong><a href="https://www.ouinfo.ca/" target="_blank" rel="noopener">ouinfo.ca</a></strong> for program requirements</li>
<li><strong><a href="https://www.ouac.on.ca/" target="_blank" rel="noopener">OUAC</a></strong> for how applications and marks are handled</li>
<li><strong>Each university's admissions page</strong> for its policy on repeats, summer courses and deadlines. Email them if it is not clear.</li>
<li><strong>Your guidance counsellor</strong> for the home school's process</li></ul>
<p>To see how the mark feeds into an application, read <a href="/top-6-average-ontario-university/">how the top 6 average works</a>.</p>"""),
            ("What parents can do", """<ul><li>Make a small table with each program, its rule on repeated courses, its rule on summer courses, and the link where you found it.</li>
<li>Ask your teen to write the email to admissions. It is good practice, and the answer is then in their inbox.</li>
<li>Agree on what success looks like: understanding the course well enough for the next one, not only a number.</li>
<li>Plan support from day one. A free assessment before the course starts shows which earlier skills need work, and you get a written plan within 24 hours. QueensCoaching does not grant credits.</li></ul>
<p><em>This guide is general information, not admission advice. University policies change; always rely on the official source.</em></p>"""),
        ],
        "faq": [
            ("Can universities tell if I took a course online or in summer school?", "Often yes. Transcripts and application records can show where and when a credit was earned. Many universities treat approved courses the same, but report your courses accurately and check each policy."),
            ("Do online courses count in the top 6 average?", "An approved Grade 12 U or M credit generally can, as long as it is finished and reported in time. Confirm with each university, since some programs have their own rules."),
            ("Can I take a missing prerequisite in the summer before university?", "Sometimes, but do not count on it. McMaster, for example, says summer courses taken right before September entry cannot be used for admission. Ask the university before you make a plan."),
            ("Is online learning required to graduate in Ontario?", "Ontario's diploma includes an online learning requirement of two credits, and families can ask to opt out. Your guidance counsellor can tell you how it applies to your teen."),
        ],
        "related": [("Top 6 average", "Guide", "/top-6-average-ontario-university/"), ("Grade 12 courses", "Guide", "/grade-12-courses-for-university-ontario/"), ("Online & summer MCV4U", "Guide", "/mcv4u-online-course-help/"), ("Online & summer SCH4U", "Guide", "/sch4u-online-course-help/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/")],
    },
    {
        "slug": "how-to-balance-chemical-equations", "kind": "guide", "card": "Grade 10–12 Chemistry", "published": "2026-12-15",
        "title": "How to Balance Chemical Equations Step by Step (SNC2D & SCH3U) | QueensCoaching",
        "desc": "How to balance chemical equations step by step, with four fully worked examples, the odd-oxygen trick, the polyatomic ion shortcut, common mistakes, and practice questions with answers. For SNC2D, SCH3U and SCH4U.",
        "h1": "How to balance chemical equations (step by step)",
        "sub": "A clear method for Ontario Grade 10, 11 and 12 students, with worked examples that build from easy to tricky, and practice questions with answers.",
        "answer": "To balance a chemical equation, count the atoms of each element on both sides, then add coefficients in front of the formulas until the counts match. Start with the most complicated formula, leave elements that stand alone, such as oxygen gas, until last, and never change the small subscripts. Finish by counting every element again.",
        "sections": [
            ("Why do equations have to balance?", """<p>In a chemical reaction, atoms are rearranged. None appear and none disappear. This is the law of conservation of mass, and a balanced equation is how we show it.</p>
<p>Two kinds of numbers appear in an equation, and mixing them up causes most of the trouble:</p>
<ul><li><strong>Subscripts</strong> are the small numbers inside a formula. H<sub>2</sub>O has two hydrogen atoms and one oxygen atom. Change a subscript and you have a different substance: H<sub>2</sub>O<sub>2</sub> is hydrogen peroxide, not water.</li>
<li><strong>Coefficients</strong> are the large numbers in front. 2H<sub>2</sub>O means two water molecules, so four hydrogen atoms and two oxygen atoms. <strong>Coefficients are the only numbers you may change.</strong></li></ul>"""),
            ("The five steps", """<ol><li><strong>Write the correct formulas</strong> for every reactant and product. Remember that some elements come in pairs: H<sub>2</sub>, N<sub>2</sub>, O<sub>2</sub>, F<sub>2</sub>, Cl<sub>2</sub>, Br<sub>2</sub> and I<sub>2</sub>.</li>
<li><strong>Count the atoms</strong> of each element on both sides in a small table.</li>
<li><strong>Start with the most complicated formula</strong>, and balance an element that appears only once on each side.</li>
<li><strong>Leave single elements until last.</strong> Changing the coefficient of O<sub>2</sub> or Al changes nothing else.</li>
<li><strong>Recount everything</strong> and reduce to the lowest whole numbers.</li></ol>"""),
            ("Example 1: burning methane", """<p>CH<sub>4</sub> + O<sub>2</sub> → CO<sub>2</sub> + H<sub>2</sub>O</p>
<ol><li><strong>Carbon:</strong> 1 on each side. Done.</li>
<li><strong>Hydrogen:</strong> 4 on the left, 2 on the right. Put 2 in front of H<sub>2</sub>O.</li>
<li><strong>Oxygen:</strong> the right side now has 2 + 2 = 4. Put 2 in front of O<sub>2</sub>.</li></ol>
<p><strong>CH<sub>4</sub> + 2O<sub>2</sub> → CO<sub>2</sub> + 2H<sub>2</sub>O</strong></p>
<div class="table-wrap"><table class="compare"><thead><tr><th>Element</th><th>Left</th><th>Right</th></tr></thead><tbody><tr><td>C</td><td>1</td><td>1</td></tr><tr><td>H</td><td>4</td><td>4</td></tr><tr><td>O</td><td>4</td><td>2 + 2 = 4</td></tr></tbody></table></div>"""),
            ("Example 2: a metal and oxygen", """<p>Al + O<sub>2</sub> → Al<sub>2</sub>O<sub>3</sub></p>
<ol><li><strong>Oxygen:</strong> it comes in 2s on the left and 3s on the right. The lowest common multiple is 6, so use 3O<sub>2</sub> and 2Al<sub>2</sub>O<sub>3</sub>.</li>
<li><strong>Aluminum:</strong> the right side now has 2 × 2 = 4. Put 4 in front of Al.</li></ol>
<p><strong>4Al + 3O<sub>2</sub> → 2Al<sub>2</sub>O<sub>3</sub></strong> (Al: 4 and 4. O: 6 and 6.)</p>"""),
            ("Example 3: the odd-oxygen trick", """<p>C<sub>2</sub>H<sub>6</sub> + O<sub>2</sub> → CO<sub>2</sub> + H<sub>2</sub>O</p>
<ol><li><strong>Carbon:</strong> 2 on the left, so 2CO<sub>2</sub>.</li>
<li><strong>Hydrogen:</strong> 6 on the left, so 3H<sub>2</sub>O.</li>
<li><strong>Oxygen:</strong> the right side has 4 + 3 = 7. An odd number cannot be made from O<sub>2</sub> with a whole number, so use a fraction for now: 7/2 O<sub>2</sub>.</li>
<li><strong>Clear the fraction:</strong> multiply every coefficient by 2.</li></ol>
<p><strong>2C<sub>2</sub>H<sub>6</sub> + 7O<sub>2</sub> → 4CO<sub>2</sub> + 6H<sub>2</sub>O</strong> (C: 4 and 4. H: 12 and 12. O: 14 and 8 + 6 = 14.)</p>"""),
            ("Example 4: keep polyatomic ions together", """<p>Al<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub> + Ca(OH)<sub>2</sub> → Al(OH)<sub>3</sub> + CaSO<sub>4</sub></p>
<p>The sulfate and hydroxide groups stay whole on both sides, so count them as units instead of splitting them into S, O and H.</p>
<ol><li><strong>Aluminum:</strong> 2 on the left, so 2Al(OH)<sub>3</sub>.</li>
<li><strong>Sulfate:</strong> 3 on the left, so 3CaSO<sub>4</sub>.</li>
<li><strong>Calcium:</strong> 3 on the right, so 3Ca(OH)<sub>2</sub>.</li>
<li><strong>Hydroxide:</strong> 3 × 2 = 6 on the left and 2 × 3 = 6 on the right. ✓</li></ol>
<p><strong>Al<sub>2</sub>(SO<sub>4</sub>)<sub>3</sub> + 3Ca(OH)<sub>2</sub> → 2Al(OH)<sub>3</sub> + 3CaSO<sub>4</sub></strong></p>"""),
            ("Common mistakes", """<ul><li><strong>Changing a subscript to make the count work.</strong> This changes the substance. If nothing balances, check the formulas first.</li>
<li><strong>Forgetting the pairs.</strong> Writing O instead of O<sub>2</sub> makes the whole equation wrong.</li>
<li><strong>Missing oxygen in two places.</strong> In combustion it is in both CO<sub>2</sub> and H<sub>2</sub>O. Add them.</li>
<li><strong>Ignoring brackets.</strong> Ca(OH)<sub>2</sub> has two oxygens and two hydrogens.</li>
<li><strong>Not reducing.</strong> 4H<sub>2</sub> + 2O<sub>2</sub> → 4H<sub>2</sub>O is balanced, but should be written as 2H<sub>2</sub> + O<sub>2</sub> → 2H<sub>2</sub>O.</li></ul>"""),
            ("Practice questions with answers", """<ol><li>N<sub>2</sub> + H<sub>2</sub> → NH<sub>3</sub></li>
<li>Na + H<sub>2</sub>O → NaOH + H<sub>2</sub></li>
<li>KClO<sub>3</sub> → KCl + O<sub>2</sub></li>
<li>C<sub>3</sub>H<sub>8</sub> + O<sub>2</sub> → CO<sub>2</sub> + H<sub>2</sub>O</li>
<li>Na<sub>3</sub>PO<sub>4</sub> + CaCl<sub>2</sub> → Ca<sub>3</sub>(PO<sub>4</sub>)<sub>2</sub> + NaCl</li></ol>
<p><strong>Answers</strong> (coefficients in order, left to right): 1) 1, 3, 2. 2) 2, 2, 2, 1. 3) 2, 2, 3. 4) 1, 5, 3, 4. 5) 2, 3, 1, 6.</p>"""),
            ("Where this shows up in Ontario courses", """<p>Balancing first appears in Grade 10 Science (<a href="/snc2d-grade-10-science-tutor-ottawa/">SNC2D</a>). In Grade 11 (<a href="/sch3u-chemistry-tutor-ottawa/">SCH3U</a>) the coefficients become mole ratios, so an unbalanced equation gives a wrong answer even when the rest of the work is perfect. In Grade 12 (<a href="/sch4u-chemistry-tutor-ottawa/">SCH4U</a>) they appear as exponents in equilibrium expressions, and redox reactions need their own balancing method. A few hours of practice in Grade 10 keeps paying off for two more years.</p>"""),
            ("What parents can do", """<ul><li>Use small objects. Coins or building blocks in two colours make it easy to see that 2H<sub>2</sub> + O<sub>2</sub> has the same pieces as 2H<sub>2</sub>O.</li>
<li>Ask for the atom-count table. If your teen can show matching numbers on both sides, the answer is right, and you do not need an answer key.</li>
<li>If balancing is always a struggle, check whether the formulas are the real problem. Naming and ion charges come first.</li>
<li>Our free assessment checks naming, formulas and balancing together, and you get a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("What is the easiest way to balance a chemical equation?", "Make a small table of atoms on each side, start with the most complicated formula, and leave single elements such as O2 until last. Then recount every element."),
            ("Can you use fractions as coefficients?", "As a step in your working, yes. For the final answer, most Ontario teachers expect the lowest whole numbers, so multiply through to clear the fraction. Some Grade 12 thermochemistry equations do keep fractions."),
            ("Why can't I change the subscripts?", "Subscripts are part of what the substance is. Changing CO to CO2 turns carbon monoxide into carbon dioxide, which is a different chemical."),
            ("What grade do you learn to balance equations in Ontario?", "It is usually taught in Grade 10 Science and used again throughout Grade 11 and Grade 12 Chemistry."),
        ],
        "related": [("SNC2D", "Grade 10 Science", "/snc2d-grade-10-science-tutor-ottawa/"), ("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("Is SCH3U hard?", "Guide", "/is-sch3u-hard/"), ("Online & summer SCH4U", "Guide", "/sch4u-online-course-help/"), ("Chemistry", "Tutor in Ottawa", "/chemistry-tutor-ottawa/")],
    },
    {
        "slug": "ib-tutor-online-ontario", "kind": "hub", "online": True, "card": "IB students, online",
        "eyebrow": "Online IB tutoring", "service": "IB Math and Science tutoring", "crumb": ("Exam Prep", "/exam-prep/"), "active": "Exam Prep",
        "title": "IB Math & Science Tutor Online (Ontario): AA, AI, Chemistry, Physics, Biology | QueensCoaching",
        "desc": "Live 1-on-1 online IB tutoring for Ontario students: Math Analysis and Approaches or Applications and Interpretation, IB Chemistry, Physics and Biology, SL and HL, alongside the Ontario credit. Book a free assessment.",
        "h1": "IB Math &amp; Science tutor online for Ontario students",
        "sub": "Live 1-on-1 coaching by video for students in an IB Diploma Programme at an Ontario school: the IB course, the Ontario credit that runs alongside it, and the internal assessment, with the work kept your teen's own.",
        "answer": "QueensCoaching coaches IB Diploma Math and Science students online, live and 1-on-1 by video with a shared whiteboard. We work on IB Math (Analysis and Approaches or Applications and Interpretation) and IB Chemistry, Physics and Biology at SL and HL, and we keep the Ontario course your teen is credited with in view at the same time. Every student starts with a free assessment and a written plan within 24 hours.",
        "sections": [
            ("What makes IB different from a regular Ontario course", """<p>In Ontario, most IB Diploma students earn Ontario credits such as MHF4U, MCV4U or SCH4U while following the IB course. The topics overlap a lot, but the two systems ask for different things:</p>
<div class="table-wrap"><table class="compare"><thead><tr><th></th><th>Ontario course</th><th>IB Diploma course</th></tr></thead><tbody>
<tr><td><strong>Length</strong></td><td>One semester or one year</td><td>Two years, with exams at the end</td></tr>
<tr><td><strong>Marks</strong></td><td>Percentage, mostly from work during the course</td><td>Grade 1 to 7, mostly from final exams in May of the last year</td></tr>
<tr><td><strong>Coursework</strong></td><td>Tests, labs and a culminating task</td><td>One major internal assessment per subject, marked against published criteria</td></tr>
<tr><td><strong>Questions</strong></td><td>Usually close to what was practised</td><td>Often unfamiliar, combining several topics in one question</td></tr>
</tbody></table></div>
<p>A student can do well on school tests and still find IB exam papers hard, because they have to apply ideas in a way they have not seen. That is the gap we work on.</p>"""),
            ("IB Math: AA or AI, SL or HL", """<p>IB Mathematics comes in two courses, each at Standard Level (SL) or Higher Level (HL):</p>
<ul><li><strong>Analysis and Approaches (AA)</strong> is more algebraic and abstract, with more calculus and proof. HL includes extra topics such as complex numbers and differential equations.</li>
<li><strong>Applications and Interpretation (AI)</strong> puts more weight on modelling, statistics and using technology.</li></ul>
<p>Both include the <strong>mathematical exploration</strong>, a written investigation worth 20% of the IB grade at SL and HL. We help students pick a topic that is manageable, understand the assessment criteria and check their mathematics. The writing and the ideas stay the student's own, as the IB requires. The IB has published a new mathematics course for first assessment in 2029, so current Diploma students are still on the existing AA and AI courses.</p>"""),
            ("IB Chemistry, Physics and Biology", """<p>The IB science courses were redesigned for exams from 2025. Chemistry is now organized around two big ideas, structure and reactivity, rather than a long list of topics, and Physics and Biology were reorganized into themes as well. Each science includes an individual <strong>scientific investigation</strong> as the internal assessment, and students also take part in a collaborative sciences project.</p>
<p>Where students usually ask for help:</p>
<ul><li><strong>Chemistry:</strong> stoichiometry and equilibrium calculations, and HL topics that go further than SCH4U, such as more detailed electron configurations and acid-base equilibrium calculations.</li>
<li><strong>Physics:</strong> the math, especially rearranging, vectors and graphs. See <a href="/online-physics-tutor-ontario/">online Physics tutoring</a>.</li>
<li><strong>Biology:</strong> the volume of detail and data-based questions. See <a href="/online-biology-tutor-ontario/">online Biology tutoring</a>.</li>
<li><strong>All three:</strong> planning an investigation, handling uncertainty in data, and writing a clear evaluation.</li></ul>"""),
            ("Keeping the Ontario credit and the IB course in step", """<p>Because the Ontario mark goes on the transcript that universities see, it matters as much as the IB grade for admission in Ontario. We keep a single list of what each system expects, so your teen studies the overlap once and knows which topics are "IB only" or "Ontario only". For example, MCV4U covers lines and planes in three dimensions, which IB Math AA SL does not, while AA includes statistics and probability that are not in MCV4U. How your school combines the two is set locally, so we start from your teen's own course outlines.</p>
<p>Applying to Ontario universities? Read <a href="/grade-12-courses-for-university-ontario/">which Grade 12 courses programs ask for</a> and <a href="/top-6-average-ontario-university/">how the top 6 average works</a>, then confirm how each program treats IB results on its own admission page.</p>"""),
            ("How we plan a two-year course", """<ol><li><strong>First year:</strong> build the foundations properly. Many IB difficulties are really Grade 10 algebra or Grade 11 chemistry gaps, and we fix the basics while we cover the curriculum.</li>
<li><strong>Internal assessment window:</strong> extra sessions on planning, criteria and checking the math or data analysis, never writing it for the student.</li>
<li><strong>Final year, autumn:</strong> mixed past-paper style questions each week, so earlier topics stay fresh.</li>
<li><strong>Final year, spring:</strong> timed papers, marked against IB-style markschemes, and a list of the errors that keep repeating.</li></ol>
<p>Personalized digital notes follow every session, and stationery is shipped within Canada.</p>"""),
            ("What parents can do", """<ul><li>Ask the school for the internal assessment calendar early. Several subjects often fall due in the same few weeks.</li>
<li>Check which IB subjects and levels your teen's target university programs expect, and how Ontario credits are reported.</li>
<li>Watch for a teen who is doing well on tests but dreading the IB papers. That is usually the time to get help.</li>
<li>Book a free online assessment. We check the foundations behind the IB course and send a written plan within 24 hours.</li></ul>
<p><em>QueensCoaching is an independent tutoring service and is not affiliated with the International Baccalaureate Organization.</em></p>"""),
        ],
        "faq": [
            ("Do you tutor both IB Math AA and AI?", "Yes, at SL and HL. We also coach IB Chemistry, Physics and Biology at both levels, live and 1-on-1 online."),
            ("Can you help with the IB math exploration or science internal assessment?", "We help with choosing a manageable topic, understanding the criteria and checking the mathematics or data analysis. The work itself must stay the student's own, as IB rules require, so we never write any part of it."),
            ("My teen is in Grade 11 IB. Is that too early for help?", "No. The first year is the best time to fix gaps, because IB exams at the end of the second year cover both years."),
            ("Do you offer in-person IB tutoring?", "In-person coaching is available in Ottawa only. IB students elsewhere in Ontario, in Canada or abroad work with us online."),
        ],
        "related": [("AP tutoring", "Online", "/ap-tutor-online/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("Exam Prep", "IB, AP & finals", "/exam-prep/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/")],
    },
    {
        "slug": "ap-tutor-online", "kind": "hub", "online": True, "card": "AP students, online",
        "eyebrow": "Online AP tutoring", "service": "AP Calculus, Chemistry and Physics tutoring", "crumb": ("Exam Prep", "/exam-prep/"), "active": "Exam Prep",
        "title": "AP Calculus, Chemistry & Physics Tutor Online: AB, BC, Physics 1, 2 & C | QueensCoaching",
        "desc": "Live 1-on-1 online AP tutoring for AP Calculus AB and BC, AP Chemistry, AP Physics 1, 2 and C, and AP Biology, for Ontario and international students. How AP fits with MCV4U, SCH4U and SPH4U. Book a free assessment.",
        "h1": "AP Calculus, Chemistry &amp; Physics tutor online",
        "sub": "Live 1-on-1 coaching by video for students taking AP courses at school or preparing for an AP exam on their own, in Ontario or anywhere else.",
        "answer": "QueensCoaching coaches AP Calculus AB and BC, AP Chemistry, AP Physics 1, 2 and C, and AP Biology online, live and 1-on-1 by video with a shared whiteboard. For Ontario students, we map the AP course against the Ontario credit it sits beside, such as MCV4U, SCH4U or SPH4U, so nothing is taught twice and nothing is missed. Every student starts with a free assessment and a written plan within 24 hours.",
        "sections": [
            ("Which AP courses we coach", """<div class="table-wrap"><table class="compare"><thead><tr><th>AP course</th><th>Closest Ontario course</th><th>What goes beyond it</th></tr></thead><tbody>
<tr><td><strong>AP Calculus AB</strong></td><td><a href="/mcv4u-calculus-vectors-tutor-ottawa/">MCV4U</a> (calculus part)</td><td>Integrals, area and accumulation</td></tr>
<tr><td><strong>AP Calculus BC</strong></td><td>MCV4U plus first-year university calculus</td><td>Everything in AB, plus series, parametric and polar functions</td></tr>
<tr><td><strong>AP Chemistry</strong></td><td><a href="/sch4u-chemistry-tutor-ottawa/">SCH4U</a></td><td>More quantitative equilibrium, acid-base and thermodynamics questions</td></tr>
<tr><td><strong>AP Physics 1 and 2</strong></td><td><a href="/sph3u-physics-tutor-ottawa/">SPH3U</a> and <a href="/sph4u-physics-tutor-ottawa/">SPH4U</a></td><td>Algebra-based, but with more explaining and reasoning in words</td></tr>
<tr><td><strong>AP Physics C</strong></td><td>SPH4U plus calculus</td><td>Mechanics, and electricity and magnetism, using derivatives and integrals</td></tr>
<tr><td><strong>AP Biology</strong></td><td><a href="/sbi4u-biology-tutor-ottawa/">SBI4U</a></td><td>More experimental design and statistics on data</td></tr>
</tbody></table></div>
<p>The comparison is a general guide. Some schools build an AP course into the Ontario credit, and others run it separately, so we start with your teen's own course outline.</p>"""),
            ("One calculus question, two levels", """<p>The clearest way to see what AP adds is a single example. Find the area between y = x<sup>2</sup> and the x-axis from x = 0 to x = 3.</p>
<ol><li><strong>MCV4U</strong> does not ask this: the course covers derivatives but not integrals. A student could only estimate the area with rectangles.</li>
<li><strong>AP Calculus AB</strong> uses an antiderivative. The antiderivative of x<sup>2</sup> is x<sup>3</sup>/3.</li>
<li>Evaluate from 0 to 3: 3<sup>3</sup>/3 − 0<sup>3</sup>/3 = 27/3 = <strong>9 square units</strong>.</li>
<li><strong>Check with rectangles.</strong> Three rectangles of width 1, using right endpoints, give 1 + 4 + 9 = 14, an overestimate. Left endpoints give 0 + 1 + 4 = 5, an underestimate. The exact answer, 9, lies between them.</li></ol>
<p>Students who are strong in derivatives usually learn integration quickly. Students who are shaky in algebra find it much harder, which is why we check that first.</p>"""),
            ("The AP exam in May", """<p>AP exams are set by the College Board, written in May, and scored from 1 to 5. Calculus, Chemistry, Physics and Biology are <strong>hybrid digital</strong> exams: students answer the multiple-choice questions in the Bluebook app, then read the free-response questions on screen and write their answers by hand in a paper booklet. That means practice should include both: fast multiple choice on a screen, and full written solutions with every step shown. Exam dates, fees and registration are handled by the school or an authorized test centre. See the <a href="https://apstudents.collegeboard.org/" target="_blank" rel="noopener">College Board's AP student site</a> for the current schedule.</p>"""),
            ("Taking an AP exam without an AP class", """<p>Some Ontario students prepare for an AP exam on their own, for example AP Calculus BC after finishing MCV4U early. It can work well for a motivated student, with a few cautions:</p>
<ul><li><strong>Register early.</strong> Students need a school or test centre that will let them write, and deadlines are in the autumn.</li>
<li><strong>Cover the whole course description.</strong> The College Board publishes the topics for every course. A self-study plan should tick off each one, not only the topics that overlap with school.</li>
<li><strong>Protect the Ontario marks.</strong> For admission to Ontario universities, the Grade 12 course marks usually matter most. How each university uses AP scores differs, so check its admission and transfer credit pages.</li></ul>"""),
            ("How online AP sessions run", """<ul><li><strong>A free assessment</strong> with a foundations check in algebra, trigonometry or chemistry calculations, depending on the course.</li>
<li><strong>A study map</strong> that lines up the AP course and the Ontario course week by week.</li>
<li><strong>Free-response practice</strong> on the shared whiteboard, so the coach sees each step as your teen writes it.</li>
<li><strong>Timed practice</strong> in the spring, using the College Board's released questions, then reviewing every lost mark.</li>
<li><strong>Digital notes</strong> after each session, stationery shipped within Canada, and a monthly note for parents.</li></ul>"""),
            ("What parents can do", """<ul><li>Ask the school how the AP course relates to the Ontario credit, and whether the AP exam is expected or optional.</li>
<li>Check whether the universities your teen is considering give credit or advanced standing for AP scores, on their own admission pages.</li>
<li>Look at the calendar: AP exams in May can overlap with Ontario culminating tasks and, for Grade 12 students, the end of the admission cycle.</li>
<li>Book a free online assessment. You get a written plan within 24 hours.</li></ul>
<p><em>AP and Advanced Placement are trademarks of the College Board. QueensCoaching is not affiliated with the College Board.</em></p>"""),
        ],
        "faq": [
            ("Which AP courses do you tutor?", "AP Calculus AB and BC, AP Chemistry, AP Physics 1, AP Physics 2, AP Physics C (Mechanics and Electricity and Magnetism) and AP Biology, live and 1-on-1 online."),
            ("Is AP Calculus the same as MCV4U?", "No. They overlap on derivatives, but MCV4U includes vectors, lines and planes, while AP Calculus includes integrals, and BC adds series. We map both so your teen covers each once."),
            ("Can my teen self-study for an AP exam with your help?", "Yes, as long as they can register with a school or authorized test centre. We build a plan from the College Board's course description and practise with released questions."),
            ("Do you tutor AP students outside Ontario?", "Yes. We coach AP students across Canada and abroad, in their time zone. In-person sessions are available in Ottawa only."),
        ],
        "related": [("IB tutoring", "Online", "/ib-tutor-online-ontario/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("Is MCV4U hard?", "Guide", "/is-mcv4u-hard/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("Exam Prep", "IB, AP & finals", "/exam-prep/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/")],
    },
    {
        "slug": "mcr3u-vs-mcf3m", "kind": "guide", "card": "Choosing Grade 11 math", "published": "2027-01-01",
        "title": "MCR3U vs MCF3M: Which Grade 11 Math Should Your Teen Take? | QueensCoaching",
        "desc": "MCR3U (Functions, university) vs MCF3M (Functions and Applications, university/college): topics, the same question at both levels, where each leads in Grade 12, and how to decide. For Ontario families.",
        "h1": "MCR3U vs MCF3M: which Grade 11 math?",
        "sub": "A practical comparison for families choosing Grade 11 courses: what is different, which Grade 12 courses each one leads to, and five questions to help you decide.",
        "answer": "MCR3U (Functions) is the Grade 11 university math course and the normal route to MHF4U and MCV4U, which engineering, science, computer science and many business programs require. MCF3M (Functions and Applications) covers fewer, more applied topics and leads to MDM4U and college math, but not directly to MHF4U. If Grade 12 Advanced Functions or Calculus might be needed, MCR3U is usually the course to take.",
        "sections": [
            ("MCR3U and MCF3M side by side", """<div class="table-wrap"><table class="compare"><thead><tr><th></th><th>MCR3U · University</th><th>MCF3M · University/College</th></tr></thead><tbody>
<tr><td><strong>Full name</strong></td><td>Functions</td><td>Functions and Applications</td></tr>
<tr><td><strong>Prerequisite</strong></td><td>MPM2D</td><td>MPM2D or MFM2P</td></tr>
<tr><td><strong>Strands</strong></td><td>Characteristics of functions, exponential functions, discrete functions, trigonometric functions</td><td>Quadratic functions, exponential functions, trigonometric functions</td></tr>
<tr><td><strong>Algebra</strong></td><td>Heavy: function notation, inverses, rational expressions, proving trig identities</td><td>Lighter: more graphs, tables and real situations</td></tr>
<tr><td><strong>Leads to</strong></td><td>MHF4U, then MCV4U; MDM4U</td><td>MDM4U, MAP4C, MCT4C</td></tr>
</tbody></table></div>
<p>Both are full Grade 11 math credits. The difference is how far each one can take your teen in Grade 12.</p>"""),
            ("The same idea at both levels", """<p>Both courses include money that grows over time. Here is how the question changes.</p>
<p><strong>An MCF3M-style question.</strong> $1,000 is invested at 4% interest, compounded annually. What is it worth after 5 years?</p>
<ol><li>Use A = P(1 + i)<sup>n</sup>, with P = 1000, i = 0.04 and n = 5.</li>
<li>A = 1000(1.04)<sup>5</sup> = 1000 × 1.2166529 = <strong>$1,216.65</strong>.</li></ol>
<p><strong>An MCR3U-style question.</strong> A student deposits $1,000 at the end of every year for 5 years, at 4% compounded annually. What is the account worth right after the last deposit?</p>
<ol><li>Each deposit grows for a different number of years, which makes a geometric series: 1000 + 1000(1.04) + 1000(1.04)<sup>2</sup> + 1000(1.04)<sup>3</sup> + 1000(1.04)<sup>4</sup>.</li>
<li>Use the annuity formula FV = R[(1 + i)<sup>n</sup> − 1] ÷ i = 1000(1.2166529 − 1) ÷ 0.04.</li>
<li>FV = 1000 × 0.2166529 ÷ 0.04 = <strong>$5,416.32</strong>.</li>
<li>Check: 5 deposits of $1,000 is $5,000, so about $416 of interest is reasonable.</li></ol>
<p>MCF3M asks students to use a model. MCR3U asks them to see where the model comes from, because that reasoning is what MHF4U builds on.</p>"""),
            ("Where each course leads", """<ul><li><strong>MCR3U → <a href="/mhf4u-advanced-functions-tutor-ottawa/">MHF4U</a> → <a href="/mcv4u-calculus-vectors-tutor-ottawa/">MCV4U</a>.</strong> The standard route for engineering, math, physical sciences, computer science, and many business and economics programs.</li>
<li><strong>MCR3U or MCF3M → <a href="/mdm4u-data-management-tutor-ottawa/">MDM4U</a>.</strong> Data Management is accepted by many social science, health and some business programs.</li>
<li><strong>MCF3M → <a href="/map4c-college-math-tutor-ottawa/">MAP4C</a> or MCT4C.</strong> The college routes. MCT4C (Mathematics for College Technology) can also be a prerequisite for MHF4U, but that adds a course and a year, so it is a back-up plan, not a shortcut.</li></ul>
<p>Requirements belong to each university or college program, so check two or three real programs on <a href="https://www.ouinfo.ca/" target="_blank" rel="noopener">ouinfo.ca</a> or the college's own page. Our guide to <a href="/grade-12-courses-for-university-ontario/">Grade 12 courses for university</a> explains how to read them.</p>"""),
            ("How to decide: five questions", """<ol><li><strong>Could your teen need MHF4U?</strong> If the honest answer is "maybe", MCR3U keeps that door open.</li>
<li><strong>How was Grade 10 algebra?</strong> Factoring, expanding and solving quadratics are used from the first week of MCR3U. A Grade 10 mark earned mostly on other units can hide a gap here.</li>
<li><strong>Did your teen take MFM2P?</strong> Then MCF3M is the usual Grade 11 course, because MCR3U expects MPM2D.</li>
<li><strong>What does the Grade 10 teacher recommend, and why?</strong> Ask which skills the advice is based on.</li>
<li><strong>What else is on the timetable?</strong> MCR3U alongside SCH3U and SPH3U is a lot of algebra in one semester. Spreading them out can help.</li></ol>"""),
            ("Can you switch after you start?", """<p>Moving from MCR3U to MCF3M early in the semester is common and usually simple. Moving the other way is harder, because MCF3M does not cover the algebra MCR3U expects. Schools set their own rules and deadlines, so talk to the guidance counsellor before the drop date. If your teen is unsure between the two, a few weeks of algebra review before the semester starts is often the difference.</p>"""),
            ("Skills to check before MCR3U", """<p>Ask your teen to try these:</p>
<ul><li>Factor x<sup>2</sup> − 5x − 14. <em>Answer: (x − 7)(x + 2).</em></li>
<li>Expand (2x − 3)<sup>2</sup>. <em>Answer: 4x<sup>2</sup> − 12x + 9.</em></li>
<li>Solve x<sup>2</sup> = 3x + 10. <em>Answer: x<sup>2</sup> − 3x − 10 = 0, so (x − 5)(x + 2) = 0 and x = 5 or x = −2.</em></li>
<li>Simplify 2<sup>3</sup> × 2<sup>−5</sup>. <em>Answer: 2<sup>−2</sup> = 1/4.</em></li></ul>
<p>If two or more feel unfamiliar, plan a review before the course, not during it. Our <a href="/exponent-laws-guide/">exponent laws guide</a> covers the last one.</p>"""),
            ("What parents can do", """<ul><li>Look up the math requirement for a few programs your teen is curious about, even loosely. It turns an abstract choice into a concrete one.</li>
<li>Keep the conversation about doors, not about ability. MCF3M is a sensible course for many students.</li>
<li>Check course selection deadlines; they usually fall in the winter for the following September.</li>
<li>Book a free assessment. We check the Grade 10 skills behind MCR3U and send a written plan within 24 hours, which you can take to the guidance meeting.</li></ul>"""),
        ],
        "faq": [
            ("Is MCF3M easier than MCR3U?", "It has less abstract algebra and fewer topics, so many students find it more manageable. It is still a real Grade 11 course, and it goes better with solid Grade 10 skills."),
            ("Can I take MHF4U after MCF3M?", "Not directly. MHF4U requires MCR3U or MCT4C. A student with MCF3M would usually take MCT4C first, or complete MCR3U. Ask your guidance counsellor about the options at your school."),
            ("Does MCF3M count for university?", "It is a university/college course and leads to MDM4U, which some university programs accept. Programs that require MHF4U or MCV4U need the MCR3U route."),
            ("Do you tutor both MCR3U and MCF3M?", "Yes. We coach both 1-on-1, in person in Ottawa or live online, and can help your teen prepare the summer before Grade 11."),
        ],
        "related": [("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("Is MCR3U hard?", "Guide", "/is-mcr3u-hard/"), ("MDM4U", "Data Management", "/mdm4u-data-management-tutor-ottawa/"), ("MAP4C", "College Math", "/map4c-college-math-tutor-ottawa/"), ("MPM2D vs MFM2P", "Guide", "/mpm2d-vs-mfm2p/")],
    },
    {
        "slug": "is-mcr3u-hard", "kind": "guide", "card": "Grade 11 Functions", "published": "2027-01-01",
        "title": "Is MCR3U Hard? Grade 11 Functions Explained for Parents & Students | QueensCoaching",
        "desc": "Is MCR3U (Grade 11 Functions) hard? Why it feels like a jump from Grade 10, the four strands and where students get stuck, a worked transformations question, and how to study for it.",
        "h1": "Is MCR3U hard? Grade 11 Functions explained",
        "sub": "A plain-English guide for Ontario parents and students: why Grade 11 Functions feels different, which units cause trouble, and how to prepare so Grade 12 math goes smoothly.",
        "answer": "MCR3U is a noticeable jump from Grade 10 math, mainly because it introduces function notation and asks students to think about whole families of graphs rather than single answers. Transformations and trigonometry are usually the hardest parts. Students with solid Grade 10 factoring and exponent skills, who practise a little every day, usually do well.",
        "sections": [
            ("What is MCR3U?", """<p>MCR3U is the Ontario Grade 11 math course called Functions, University Preparation. The prerequisite is Grade 10 Principles of Mathematics (<a href="/mpm2d-math-tutor-ottawa/">MPM2D</a>), and it leads to <a href="/mhf4u-advanced-functions-tutor-ottawa/">MHF4U</a> and then <a href="/mcv4u-calculus-vectors-tutor-ottawa/">MCV4U</a>. It has four strands:</p>
<ul><li><strong>Characteristics of Functions</strong>: function notation, domain and range, inverses, transformations, and working with rational expressions</li>
<li><strong>Exponential Functions</strong>: exponent laws with rational exponents, exponential graphs and growth and decay</li>
<li><strong>Discrete Functions</strong>: sequences, series, and financial applications such as compound interest and annuities</li>
<li><strong>Trigonometric Functions</strong>: special angles, identities, the sine and cosine laws, and periodic graphs</li></ul>
<p>The <a href="/mcr3u-functions-tutor-ottawa/">MCR3U course page</a> shows how we coach each strand.</p>"""),
            ("Why MCR3U feels like a jump", """<p><strong>A new way of writing.</strong> f(x) = x<sup>2</sup> and f(x + 2) look almost the same, but mean different things. Students who treat notation as decoration lose marks across the whole course.</p>
<p><strong>Families, not single graphs.</strong> In Grade 10, a question is usually about one parabola. In Grade 11, it is about what happens to any function when it is stretched, reflected or shifted. That is a more abstract idea.</p>
<p><strong>Grade 10 algebra is assumed.</strong> Factoring, expanding, simplifying and exponent laws appear in nearly every unit, without being retaught.</p>
<p><strong>More "show that".</strong> Proving a trigonometric identity has no single answer to check against. Students have to lay out reasoning line by line.</p>"""),
            ("Which MCR3U units are hardest?", """<div class="table-wrap"><table class="compare"><thead><tr><th>Strand</th><th>Where students get stuck</th><th>The skill behind it</th></tr></thead><tbody>
<tr><td>Characteristics of Functions</td><td>Transformations in the right order; inverses; simplifying rational expressions</td><td>Factoring and fraction arithmetic</td></tr>
<tr><td>Exponential Functions</td><td>Rational and negative exponents; solving equations with a common base</td><td>Exponent laws</td></tr>
<tr><td>Discrete Functions</td><td>Choosing the right formula; annuity questions</td><td>Reading a problem carefully</td></tr>
<tr><td>Trigonometric Functions</td><td>Exact values, identities, and graphing sine and cosine with transformations</td><td>Grade 10 trig and the transformation rules from earlier in the course</td></tr>
</tbody></table></div>
<p>Transformations come back again in the trigonometry unit, so a weak start tends to hurt twice.</p>"""),
            ("A typical MCR3U question, worked through", """<p>The graph of f(x) = √x is transformed to g(x) = −2f(3(x − 4)) + 1. (a) Describe the transformations. (b) Where does the point (9, 3) on f end up? (c) State the domain and range of g.</p>
<ol><li><strong>Read the inside first.</strong> The 3 is a horizontal compression by a factor of 1/3, and x − 4 is a shift of 4 units right.</li>
<li><strong>Then the outside.</strong> The −2 is a vertical stretch by a factor of 2 and a reflection in the x-axis, and the + 1 is a shift of 1 unit up.</li>
<li><strong>Map the point.</strong> A point (x, y) on f moves to (x/3 + 4, −2y + 1). So (9, 3) moves to (3 + 4, −6 + 1) = <strong>(7, −5)</strong>.</li>
<li><strong>Check by substituting.</strong> g(7) = −2√(3 × 3) + 1 = −2(3) + 1 = −5. ✓</li>
<li><strong>Domain and range.</strong> The square root needs 3(x − 4) ≥ 0, so x ≥ 4. The reflection turns the graph downward from y = 1, so the range is y ≤ 1.</li></ol>
<p>The most common error is step 3: multiplying x by 3 instead of dividing. Checking by substitution, as in step 4, catches it every time.</p>"""),
            ("How to study for MCR3U", """<ul><li><strong>Ten minutes of algebra a day.</strong> A few factoring or exponent questions keep the basics sharp for every unit.</li>
<li><strong>Say the notation out loud.</strong> "f of x plus 2" versus "f of x, plus 2". It sounds small and prevents many mistakes.</li>
<li><strong>Sketch before you calculate.</strong> A rough graph shows whether an answer is reasonable.</li>
<li><strong>Keep a page of exact trig values</strong> and the unit circle angles, and test yourself until they are automatic.</li>
<li><strong>Redo test mistakes a week later</strong>, without looking at the correction.</li></ul>"""),
            ("Why MCR3U matters for Grade 12", """<p>MHF4U starts where MCR3U ends: more functions, more transformations, logarithms and radians. A student who scrapes through Grade 11 Functions often finds Advanced Functions much harder. Our guide <a href="/is-mhf4u-hard/">Is MHF4U hard?</a> explains what comes next. If your teen is still choosing a Grade 11 course, see <a href="/mcr3u-vs-mcf3m/">MCR3U vs MCF3M</a>.</p>"""),
            ("What parents can do", """<ul><li>Ask to see one returned test and look at where marks were lost: notation, algebra or the new idea itself.</li>
<li>Find out when the trigonometry unit starts. It is a good time for extra support.</li>
<li>Encourage short daily practice instead of long sessions the night before.</li>
<li>Book a free assessment. We check the Grade 10 skills behind MCR3U, fix the basics while we cover the curriculum, and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Is MCR3U harder than MPM2D?", "Most students find it harder, because it is more abstract and assumes Grade 10 algebra is automatic. Students with strong factoring and exponent skills adjust quickly."),
            ("What is the hardest unit in MCR3U?", "Many students say trigonometric functions, because it combines exact values, identities and graphing with transformations. Others find transformations in the first strand hardest."),
            ("Do I need MCR3U for university?", "MCR3U is the prerequisite for MHF4U, which many engineering, science, computer science and business programs require. Check each program's requirements on its admission page."),
            ("Can you help with MCR3U taken online or in summer school?", "Yes. We follow the same Ontario curriculum wherever the course is taken. The credit comes from the student's school."),
        ],
        "related": [("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("MCR3U vs MCF3M", "Guide", "/mcr3u-vs-mcf3m/"), ("Is MHF4U hard?", "Guide", "/is-mhf4u-hard/"), ("Exponent laws", "Guide", "/exponent-laws-guide/"), ("Online Math", "Ontario curriculum", "/online-math-tutor-ontario/")],
    },
    {
        "slug": "online-tutor-richmond-hill-vaughan", "kind": "hub", "online": True, "card": "Richmond Hill & Vaughan, online",
        "eyebrow": "Online tutoring for Richmond Hill and Vaughan students", "service": "Math and science tutoring", "crumb": ("Areas", "/areas/"), "active": "Areas",
        "title": "Online Math & Science Tutor for Richmond Hill & Vaughan Students: Grade 9–12 | QueensCoaching",
        "desc": "Live 1-on-1 online Math, Chemistry, Physics and Biology tutoring for Richmond Hill and Vaughan high school students: French immersion to English science, recovering after a low first test, and Grade 12 STEM course loads. Online only.",
        "h1": "Online Math &amp; Science tutor for Richmond Hill &amp; Vaughan students",
        "sub": "Live 1-on-1 coaching by video for Grade 9–12 students in Richmond Hill and Vaughan: switching from French to English science, turning a semester around after a low first test, and planning a Grade 12 STEM year. Online only.",
        "answer": "QueensCoaching tutors Richmond Hill and Vaughan high school students online, live and 1-on-1 by video with a shared whiteboard. Families often come to us after a disappointing first test, when a student moves from French immersion to science in English, or when Grade 12 includes several math and science courses at once. We have no office in York Region; in-person coaching is offered in Ottawa only.",
        "sections": [
            ("After a low first test: a four-week turnaround", """<p>The first unit test of a Grade 11 or 12 course is often the moment families realize something is wrong. The mark matters less than what caused it. Here is how we use the weeks after it:</p>
<ol><li><strong>Read the test together.</strong> In the free assessment we sort every lost mark into one of three groups: a concept not understood, an earlier skill missing, or a careless slip.</li>
<li><strong>Week 1: the earlier skill.</strong> If factoring, unit conversion or rearranging formulas caused half the errors, that comes first, because it will affect every later test.</li>
<li><strong>Weeks 2 and 3: the current unit.</strong> New work, with the repaired skill used in every problem. We fix the basics while we cover the curriculum.</li>
<li><strong>Week 4: a practice test</strong> under time, then a short note to parents on what changed.</li></ol>
<p>In Ontario, most of a Grade 11 or 12 mark comes from work during the course, so one weak test early on can usually be balanced by steady work afterwards. Ask the teacher how the course mark is calculated, as the rules for later evidence vary by school.</p>"""),
            ("From French immersion to science in English", """<p>Some students take Grade 9 and 10 Science or Math in French, then take Grade 11 and 12 Chemistry, Physics or Calculus in English. The science is the same, but the words are not, and the early tests can feel harder than they should.</p>
<div class="table-wrap"><table class="compare"><thead><tr><th>Learned in French</th><th>Used in English courses</th></tr></thead><tbody>
<tr><td>la masse molaire</td><td>molar mass</td></tr>
<tr><td>l'accélération, la vitesse</td><td>acceleration, velocity (and speed, which is different)</td></tr>
<tr><td>la pente</td><td>slope</td></tr>
<tr><td>la mise en évidence</td><td>factoring out a common factor</td></tr>
</tbody></table></div>
<p>We keep a running two-language glossary for the student, and practise the English phrasing of test questions such as "explain", "justify" and "show that". Sessions are in English; a few French terms are used as a bridge where they help.</p>"""),
            ("A Grade 12 STEM year, planned", """<p>Students heading to engineering, computer science or physical sciences often take <a href="/mhf4u-advanced-functions-tutor-ottawa/">MHF4U</a>, <a href="/mcv4u-calculus-vectors-tutor-ottawa/">MCV4U</a>, <a href="/sph4u-physics-tutor-ottawa/">SPH4U</a> and <a href="/sch4u-chemistry-tutor-ottawa/">SCH4U</a> in the same year. Three things make that year easier:</p>
<ul><li><strong>MHF4U before or alongside MCV4U.</strong> Calculus uses everything from Advanced Functions, especially rational functions and trig.</li>
<li><strong>Physics after or with the vector unit.</strong> SPH4U uses vector components from the start. If MCV4U's vectors come later in the year, we preview them early.</li>
<li><strong>One shared calendar.</strong> We put every test date from all four course outlines on one page and plan sessions before the busiest weeks.</li></ul>
<p>See <a href="/grade-12-courses-for-university-ontario/">which Grade 12 courses programs ask for</a>, and <a href="/is-mcv4u-hard/">Is MCV4U hard?</a> for what to expect.</p>"""),
            ("Grade 9 and 10: building the base early", """<p>Many families contact us about Grade 12, but the fix is often in Grade 9 or 10. We also coach <a href="/mth1w-grade-9-math-tutor-ottawa/">MTH1W</a> and the EQAO assessment, <a href="/mpm2d-math-tutor-ottawa/">MPM2D</a>, <a href="/snc1w-grade-9-science-tutor-ottawa/">SNC1W</a> and <a href="/snc2d-grade-10-science-tutor-ottawa/">SNC2D</a>. An hour a week in Grade 10 is usually easier on everyone than three hours a week in Grade 12.</p>"""),
            ("School boards in Richmond Hill and Vaughan", """<p>English-language public high schools in Richmond Hill and Vaughan are part of the York Region District School Board (YRDSB), and English Catholic high schools are part of the York Catholic District School Board (YCDSB). French-language schools in the area belong to Conseil scolaire Viamonde or Conseil scolaire catholique MonAvenir. All follow the Ontario curriculum, so course codes mean the same thing everywhere. We work from your teen's own course outline and test dates.</p>
<p>QueensCoaching is an independent, Ottawa-based tutoring service. We are not affiliated with any of these boards or any school, and we have no office or tutors in Richmond Hill or Vaughan.</p>"""),
            ("What parents can do", """<ul><li>After a low test, ask to see the paper before deciding what to do. The pattern of errors tells you more than the mark.</li>
<li>If your teen studied science in French, ask the teacher for a list of key English terms for the first unit.</li>
<li>For a heavy Grade 12, ask the guidance counsellor whether the order of courses across semesters can be changed.</li>
<li>Book a free online assessment and bring the test or course outline. You get a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Do you offer in-person tutoring in Richmond Hill or Vaughan?", "No. We work with Richmond Hill and Vaughan students online only, live and 1-on-1 by video. In-person sessions are offered in Ottawa."),
            ("Can you help a student who did French immersion?", "Yes. Sessions are in English, and we build a glossary that links the French terms your teen already knows to the English ones used in Grade 11 and 12 courses."),
            ("My teen just got a low mark on the first test. Is it too late?", "Usually not. Most of the course is still ahead. We start by finding the cause of the lost marks, then plan the next few weeks around it."),
            ("Can you coach several courses for one student?", "Yes. We coach Math, Chemistry, Physics and Biology, and can plan sessions across courses so the busiest test weeks are covered."),
        ],
        "related": [("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("Online Physics", "Ontario curriculum", "/online-physics-tutor-ontario/"), ("Markham", "Students, online", "/online-tutor-markham/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/")],
    },
    {
        "slug": "online-tutor-burlington-milton", "kind": "hub", "online": True, "card": "Burlington & Milton, online",
        "eyebrow": "Online tutoring for Burlington and Milton students", "service": "Math and science tutoring", "crumb": ("Areas", "/areas/"), "active": "Areas",
        "title": "Online Math & Science Tutor for Burlington & Milton Students: Grade 9–12 | QueensCoaching",
        "desc": "Live 1-on-1 online Math and Science tutoring for Burlington and Milton high school students: Grade 9 and EQAO, choosing Grade 10 and 11 courses, college and apprenticeship pathways, and SHSM students. Online only.",
        "h1": "Online Math &amp; Science tutor for Burlington &amp; Milton students",
        "sub": "Live 1-on-1 coaching by video for Burlington and Milton families: a strong start in Grade 9, the course choices that open or close doors, and college and apprenticeship routes as well as university. Online only.",
        "answer": "QueensCoaching tutors Burlington and Milton students in Grade 9–12 Math and Science online, live and 1-on-1 by video with a shared whiteboard. We help with the Grade 9 transition and EQAO, with choosing between Grade 10 and 11 course types, and with college-preparation courses as well as university ones. We have no office in Halton Region; in-person coaching is offered in Ottawa only.",
        "sections": [
            ("Grade 9: the first high school year", """<p>Grade 9 Math (<a href="/mth1w-grade-9-math-tutor-ottawa/">MTH1W</a>) and Science (<a href="/snc1w-grade-9-science-tutor-ottawa/">SNC1W</a>) are taken by every student in the same de-streamed course. From 2026–27, the EQAO Grade 9 Math assessment is worth 20% of the MTH1W mark, and Grade 9 Science has a written final exam worth 20%, so the first year counts more than it used to. Parents often ask us what to watch for:</p>
<ul><li><strong>Marks that drop from Grade 8</strong>, even though homework seems fine. That usually means one missing skill, such as fractions or integers.</li>
<li><strong>Long "explain" questions in science</strong>, which Grade 8 rarely asked for.</li>
<li><strong>No study routine.</strong> High school tests cover more material than elementary ones.</li></ul>
<p>Our guide to <a href="/how-to-prepare-for-eqao-grade-9-math/">preparing for EQAO Grade 9 Math</a> has a three-week plan.</p>"""),
            ("The course choices that matter most", """<p>Ontario course codes end in a letter that shows the type of course, and the choices in Grade 10 and 11 decide which Grade 12 courses are possible:</p>
<div class="table-wrap"><table class="compare"><thead><tr><th>When</th><th>The choice</th><th>Our guide</th></tr></thead><tbody>
<tr><td>Grade 10 math</td><td>MPM2D (academic) or MFM2P (applied)</td><td><a href="/mpm2d-vs-mfm2p/">MPM2D vs MFM2P</a></td></tr>
<tr><td>Grade 11 math</td><td>MCR3U, MCF3M or MBF3C</td><td><a href="/mcr3u-vs-mcf3m/">MCR3U vs MCF3M</a></td></tr>
<tr><td>Grade 11 science</td><td>U courses such as SBI3U, or college courses such as SBI3C</td><td><a href="/sbi3c-college-biology-tutor-ottawa/">SBI3C</a> and <a href="/is-sbi3u-hard/">Is SBI3U hard?</a></td></tr>
<tr><td>Grade 12</td><td>U, M or C courses, depending on the program</td><td><a href="/grade-12-courses-for-university-ontario/">Grade 12 courses for university</a></td></tr>
</tbody></table></div>
<p>We are happy to talk through options in the free assessment, but the guidance counsellor and each program's own admission page have the final word.</p>"""),
            ("College and apprenticeship routes, taken seriously", """<p>Not every student is heading to university, and college programs in health, technology, skilled trades and business have their own math and science requirements. We coach the college-preparation courses with the same care:</p>
<ul><li><strong><a href="/mbf3c-college-math-tutor-ottawa/">MBF3C</a> and <a href="/map4c-college-math-tutor-ottawa/">MAP4C</a></strong>: practical math with personal finance, measurement, trigonometry and data.</li>
<li><strong><a href="/sch4c-college-chemistry-tutor-ottawa/">SCH4C</a></strong>: Grade 12 college chemistry, often needed for health programs.</li>
<li><strong>SPH4C</strong>: Grade 12 college physics for technology programs.</li></ul>
<p>Some Halton students are in a Specialist High Skills Major (SHSM), an Ontario program that bundles courses around a sector such as health and wellness or manufacturing. SHSM students often need a particular math or science credit to finish the package, and we help them get it done well.</p>"""),
            ("Fitting sessions around a commuting family", """<p>Many Burlington and Milton parents commute to work, and teens often have practices or part-time jobs. Online sessions remove the drive:</p>
<ul><li><strong>Later evening sessions</strong>, after everyone is home, or weekend mornings.</li>
<li><strong>A fixed weekly slot</strong>, which makes tutoring a routine rather than an emergency.</li>
<li><strong>Parents can watch the first session</strong> from another room, and get a monthly progress note after that.</li>
<li><strong>Digital notes</strong> after every session, and stationery shipped to your home.</li></ul>"""),
            ("School boards in Burlington and Milton", """<p>English-language public high schools in Burlington and Milton are part of the Halton District School Board (HDSB), and English Catholic high schools are part of the Halton Catholic District School Board (HCDSB). Both teach the Ontario curriculum. Timetables and exam schedules vary by school, so we plan from your teen's own course outline.</p>
<p>QueensCoaching is an independent, Ottawa-based tutoring service. We are not affiliated with HDSB, HCDSB or any school, and we have no office or tutors in Burlington or Milton.</p>"""),
            ("What parents can do", """<ul><li>Keep the Grade 8 and Grade 9 report cards side by side. A drop in one subject tells you where to look.</li>
<li>Write down two or three programs your teen is curious about, college or university, and check their requirements before course selection.</li>
<li>If your teen is in an SHSM, ask which credits are still needed to earn the SHSM seal on the diploma.</li>
<li>Book a free online assessment. We check the earlier skills behind the current course and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Do you offer in-person tutoring in Burlington or Milton?", "No. Tutoring for Burlington and Milton students is online only, live and 1-on-1 by video. In-person sessions are offered in Ottawa."),
            ("Do you tutor college courses such as MBF3C and MAP4C?", "Yes. We coach college-preparation math and science courses as well as university ones, with the same personalized notes and 1-on-1 attention."),
            ("My teen is starting Grade 9. When should we start?", "If marks were uneven in Grade 8, starting in the fall of Grade 9 is ideal, well before the EQAO window. Otherwise, the free assessment will tell you whether help is needed at all."),
            ("Can you help us choose between MPM2D and MFM2P?", "We can check the skills behind each course and share what we see. The final choice is yours, made with your teen's teacher and guidance counsellor."),
        ],
        "related": [("MTH1W", "Grade 9 Math", "/mth1w-grade-9-math-tutor-ottawa/"), ("MBF3C", "Grade 11 College Math", "/mbf3c-college-math-tutor-ottawa/"), ("EQAO Grade 9 Math", "Guide", "/how-to-prepare-for-eqao-grade-9-math/"), ("Oakville", "Students, online", "/online-tutor-oakville/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/")],
    },
    {
        "slug": "biology-tutor-ottawa", "kind": "hub", "card": "Grade 11 & 12 Biology", "eyebrow": "1-on-1 Biology tutoring", "service": "Biology tutoring",
        "title": "Biology Tutor in Ottawa: Grade 11 & 12 (SBI3U, SBI4U, SBI3C) | QueensCoaching",
        "desc": "1-on-1 Grade 11 and 12 Biology tutoring in Ottawa, in person or live online: SBI3U, SBI4U and SBI3C. Study methods that make detail stick, written-answer practice, and help for health science plans. Book a free assessment.",
        "h1": "Biology tutor in Ottawa for Grade 11 &amp; 12",
        "sub": "Personalized 1-on-1 SBI3U, SBI4U and SBI3C coaching, in person across Ottawa or live online, for students who want biology to stick and written answers to earn full marks.",
        "answer": "QueensCoaching offers 1-on-1 Grade 11 and 12 Biology tutoring in Ottawa, in person or live online, following the Ontario curriculum for SBI3U, SBI4U and SBI3C. We teach students how to learn a large amount of detail and explain it clearly in writing, and we check the chemistry behind Grade 12 biology. Every student starts with a free assessment and gets a written plan within 24 hours.",
        "sections": [
            ("Biology courses we coach", """<div class="grid" style="margin-top:8px">
<article class="card card-feature"><span class="tag">SBI3U</span><h3>Grade 11 Biology</h3><p>Diversity, evolution, genetics, animal systems and plants.</p><a class="card-link" href="/sbi3u-biology-tutor-ottawa/">View SBI3U →</a></article>
<article class="card card-feature"><span class="tag">SBI4U</span><h3>Grade 12 Biology</h3><p>Biochemistry, metabolism, molecular genetics, homeostasis, populations.</p><a class="card-link" href="/sbi4u-biology-tutor-ottawa/">View SBI4U →</a></article>
<article class="card"><span class="tag">SBI3C</span><h3>Grade 11 College Biology</h3><p>Cells, microbiology, genetics, mammal anatomy and plants.</p><a class="card-link" href="/sbi3c-college-biology-tutor-ottawa/">View SBI3C →</a></article>
</div>"""),
            ("Why biology marks slip", """<p>Biology rarely goes wrong because a student cannot understand it. It goes wrong in three quieter ways:</p>
<ul><li><strong>Studying by rereading.</strong> Notes look familiar, so the student feels ready, but cannot recall them on a blank page.</li>
<li><strong>True answers that miss the question.</strong> A written response lists facts but does not connect them to what was asked.</li>
<li><strong>Chemistry in disguise.</strong> SBI4U opens with biochemistry and metabolism. A student who has not taken <a href="/sch3u-chemistry-tutor-ottawa/">SCH3U</a> may meet polarity and bonding for the first time.</li></ul>
<p>Each of these can be fixed with method, not more hours.</p>"""),
            ("A study method we teach, in one example", """<p>Say the topic is the path of blood through the heart, a common SBI3U question. Instead of rereading:</p>
<ol><li><strong>Close the notes and draw it</strong> from memory: body → vena cava → right atrium → right ventricle → pulmonary artery → lungs → pulmonary veins → left atrium → left ventricle → aorta → body.</li>
<li><strong>Check it in another colour.</strong> The corrections are exactly what to study.</li>
<li><strong>Add one "because".</strong> "The left ventricle wall is thicker <em>because</em> it pumps blood to the whole body, not just the lungs."</li>
<li><strong>Repeat in two days</strong>, then in a week. It takes minutes, and it sticks.</li></ol>
<p>The same routine works for the steps of protein synthesis, nerve signals or the nephron. In sessions, your teen does this on the whiteboard or on paper while the coach listens for the gaps.</p>"""),
            ("Taught by someone who teaches biology", """<p>Founder and lead coach <a href="/about-harleen-kaur/">Harleen Kaur</a> is a current private high school teacher who teaches Biology, Chemistry and Math. She holds a B.Sc. and M.Sc. with a background in pharmacy, which helps when biology meets chemistry, as it does throughout Grade 12.</p>
<ul><li>Personalized notes for every unit, kept in a binder, with all stationery included</li>
<li>Written-answer practice with feedback on how marks are earned</li>
<li>Practice tests before every unit test and the final exam</li>
<li>Lab and dissection write-up help, with the work kept the student's own</li>
<li>A monthly progress note for parents</li></ul>"""),
            ("Planning for health sciences, nursing or life sciences", """<p>Students aiming for these programs usually need SBI4U and often SCH4U, and sometimes physics. Our guides <a href="/is-sbi4u-hard/">Is SBI4U hard?</a>, <a href="/is-sbi3u-hard/">Is SBI3U hard?</a> and <a href="/grade-12-courses-for-university-ontario/">Which Grade 12 courses do I need?</a> explain what to expect and how to check requirements on each program's page. Students heading to college health programs may take SBI3C; we coach that course too.</p>"""),
            ("In person across Ottawa, or online", """<p>We coach Biology students in person in <a href="/tutor-kanata-ottawa/">Kanata</a>, <a href="/tutor-barrhaven-ottawa/">Barrhaven</a>, <a href="/tutor-orleans-ottawa/">Orléans</a>, <a href="/tutor-nepean-ottawa/">Nepean</a>, <a href="/tutor-stittsville-ottawa/">Stittsville</a>, <a href="/tutor-findlay-creek-ottawa/">Findlay Creek</a> and <a href="/tutor-riverside-south-ottawa/">Riverside South</a>, and live online anywhere. Outside Ottawa, see <a href="/online-biology-tutor-ontario/">online Biology tutoring</a>.</p>"""),
            ("What parents can do", """<ul><li>Ask your teen to explain one process to you without notes. Where the story breaks is where to study.</li>
<li>Read the teacher's comments on a long-answer question, not just the mark.</li>
<li>If Grade 12 Biology is planned without Grade 11 Chemistry, plan a short review of bonding before September.</li>
<li>Book a free assessment. We check study habits, written answers and the chemistry basics, and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Which Biology courses do you tutor?", "Grade 11 SBI3U, Grade 12 SBI4U and Grade 11 College SBI3C, plus Grade 9 and 10 Science. We also coach AP and IB Biology online."),
            ("Is tutoring 1-on-1?", "Yes. Every session is one coach and one student, in person in Ottawa or live online."),
            ("How much does Biology tutoring cost?", "Every student's needs are different, so we share pricing after the free assessment, along with a written plan."),
            ("Who teaches the biology sessions?", "Founder and lead coach Harleen Kaur, a current private high school teacher of Biology, Chemistry and Math, with a B.Sc. and M.Sc. and a background in pharmacy."),
        ],
        "related": [("SBI3U", "Grade 11 Biology", "/sbi3u-biology-tutor-ottawa/"), ("SBI4U", "Grade 12 Biology", "/sbi4u-biology-tutor-ottawa/"), ("SBI3C", "College Biology", "/sbi3c-college-biology-tutor-ottawa/"), ("Is SBI3U hard?", "Guide", "/is-sbi3u-hard/"), ("Online Biology", "Ontario curriculum", "/online-biology-tutor-ontario/"), ("Chemistry", "Tutor in Ottawa", "/chemistry-tutor-ottawa/")],
    },
    {
        "slug": "how-to-do-stoichiometry", "kind": "guide", "card": "Grade 11 Chemistry", "published": "2027-01-01",
        "title": "How to Do Stoichiometry Step by Step (SCH3U) with Worked Examples | QueensCoaching",
        "desc": "How to do stoichiometry in SCH3U: the four-step mole method, fully worked mass-to-mass, limiting reagent and percentage yield examples, common mistakes, and practice questions with answers.",
        "h1": "How to do stoichiometry (SCH3U)",
        "sub": "One method that works for every Grade 11 stoichiometry question, with worked examples from simple to limiting reagent, and practice questions with answers.",
        "answer": "Stoichiometry uses a balanced equation to work out how much of one substance reacts with, or produces, another. The method is always the same: balance the equation, convert what you are given into moles, use the mole ratio from the coefficients, then convert moles into the unit the question asks for. Nearly every mistake comes from skipping the mole step or from an unbalanced equation.",
        "sections": [
            ("Why moles, not grams?", """<p>A balanced equation counts particles, not masses. In 2H<sub>2</sub> + O<sub>2</sub> → 2H<sub>2</sub>O, two molecules of hydrogen react with one molecule of oxygen. A mole is simply a fixed, very large number of particles, so the coefficients are also mole ratios: 2 mol of H<sub>2</sub> reacts with 1 mol of O<sub>2</sub>.</p>
<p>Grams do not follow that ratio, because an oxygen molecule is much heavier than a hydrogen molecule. That is why every stoichiometry question passes through moles.</p>"""),
            ("The four steps", """<ol><li><strong>Write and balance the equation.</strong> If it is not balanced, every later number is wrong. Our <a href="/how-to-balance-chemical-equations/">guide to balancing equations</a> covers this.</li>
<li><strong>Convert the given amount to moles.</strong> For a mass, n = m ÷ M, where M is the molar mass from the periodic table.</li>
<li><strong>Use the mole ratio.</strong> Moles wanted = moles given × (coefficient of wanted ÷ coefficient of given).</li>
<li><strong>Convert to the unit asked for.</strong> For a mass, m = n × M. Then round to the right number of significant figures.</li></ol>
<p>Write the units on every number. If the units cancel correctly, the setup is almost always right.</p>"""),
            ("Example 1: mass to mass", """<p>Propane burns in oxygen: C<sub>3</sub>H<sub>8</sub> + 5O<sub>2</sub> → 3CO<sub>2</sub> + 4H<sub>2</sub>O. What mass of carbon dioxide forms when 22.0 g of propane burns completely?</p>
<ol><li><strong>Balanced?</strong> C: 3 and 3. H: 8 and 8. O: 10 and 6 + 4 = 10. ✓</li>
<li><strong>Moles of propane.</strong> M(C<sub>3</sub>H<sub>8</sub>) = 3(12.01) + 8(1.01) = 44.11 g/mol. n = 22.0 g ÷ 44.11 g/mol = 0.4988 mol.</li>
<li><strong>Mole ratio.</strong> 3 mol CO<sub>2</sub> for every 1 mol C<sub>3</sub>H<sub>8</sub>, so n(CO<sub>2</sub>) = 0.4988 × 3 = 1.496 mol.</li>
<li><strong>Mass of CO<sub>2</sub>.</strong> M(CO<sub>2</sub>) = 12.01 + 2(16.00) = 44.01 g/mol. m = 1.496 mol × 44.01 g/mol = <strong>65.9 g</strong>.</li></ol>
<p><strong>Sense check:</strong> each propane molecule makes three CO<sub>2</sub> molecules of about the same molar mass, so roughly three times the mass, 66 g, is reasonable.</p>"""),
            ("Example 2: limiting reagent", """<p>Aluminum reacts with chlorine: 2Al + 3Cl<sub>2</sub> → 2AlCl<sub>3</sub>. A reaction starts with 5.40 g of Al and 14.2 g of Cl<sub>2</sub>. What mass of AlCl<sub>3</sub> can form, and how much of the excess reactant is left?</p>
<ol><li><strong>Moles of each.</strong> Al: 5.40 ÷ 26.98 = 0.2001 mol. Cl<sub>2</sub>: 14.2 ÷ 70.90 = 0.2003 mol.</li>
<li><strong>Find the limiting reagent.</strong> To use all the Al, you need 0.2001 × 3/2 = 0.3002 mol Cl<sub>2</sub>. There is only 0.2003 mol, so <strong>chlorine is limiting</strong>. (Having a similar number of moles of each does not mean they are in the right ratio.)</li>
<li><strong>Product from the limiting reagent.</strong> n(AlCl<sub>3</sub>) = 0.2003 × 2/3 = 0.1335 mol. M(AlCl<sub>3</sub>) = 26.98 + 3(35.45) = 133.33 g/mol. m = 0.1335 × 133.33 = <strong>17.8 g</strong>.</li>
<li><strong>Excess left over.</strong> Al used = 0.1335 mol (2 Al for every 2 AlCl<sub>3</sub>), which is 0.1335 × 26.98 = 3.60 g. Left over: 5.40 − 3.60 = <strong>1.80 g of Al</strong>.</li></ol>
<p><strong>Check by mass:</strong> 3.60 g Al + 14.2 g Cl<sub>2</sub> = 17.8 g, the same as the product. Mass is conserved. ✓</p>"""),
            ("Example 3: percentage yield", """<p>In the reaction above, a student actually collects 15.1 g of AlCl<sub>3</sub>. What is the percentage yield?</p>
<ol><li>The theoretical yield is the amount calculated in Example 2: 17.8 g.</li>
<li>Percentage yield = actual ÷ theoretical × 100% = 15.1 ÷ 17.8 × 100% = <strong>84.8%</strong>.</li></ol>
<p>A yield over 100% is a signal to look for an error, such as a product that was still wet when it was weighed.</p>"""),
            ("Common mistakes", """<ul><li><strong>Going straight from grams to grams</strong> with the coefficients. The ratio only works in moles.</li>
<li><strong>Flipping the ratio.</strong> Write it as "wanted over given" with the formulas next to the numbers, so it is easy to check.</li>
<li><strong>Using diatomic molar masses wrongly.</strong> Cl<sub>2</sub> is 70.90 g/mol, not 35.45.</li>
<li><strong>Picking the limiting reagent by the smaller mass</strong> or the smaller number of moles, without using the ratio.</li>
<li><strong>Rounding too early.</strong> Keep an extra digit until the last step, then round to match the data.</li></ul>"""),
            ("Practice questions with answers", """<ol><li>How many moles of O<sub>2</sub> are needed to burn 0.50 mol of CH<sub>4</sub>? (CH<sub>4</sub> + 2O<sub>2</sub> → CO<sub>2</sub> + 2H<sub>2</sub>O)</li>
<li>What mass of O<sub>2</sub> forms when 24.5 g of KClO<sub>3</sub> decomposes? (2KClO<sub>3</sub> → 2KCl + 3O<sub>2</sub>)</li>
<li>28.0 g of N<sub>2</sub> reacts with 8.0 g of H<sub>2</sub> (N<sub>2</sub> + 3H<sub>2</sub> → 2NH<sub>3</sub>). Which is limiting, and what mass of NH<sub>3</sub> can form?</li></ol>
<p><strong>Answers:</strong> 1) 1.0 mol. 2) 24.5 ÷ 122.55 = 0.200 mol KClO<sub>3</sub>, × 3/2 = 0.300 mol O<sub>2</sub>, × 32.00 = 9.60 g. 3) 0.999 mol N<sub>2</sub> needs 3.00 mol H<sub>2</sub>, and 3.96 mol are available, so N<sub>2</sub> is limiting. 0.999 × 2 = 2.00 mol NH<sub>3</sub>, × 17.04 = 34.1 g.</p>"""),
            ("Where stoichiometry shows up next", """<p>In <a href="/sch3u-chemistry-tutor-ottawa/">SCH3U</a>, the same four steps return in the solutions unit (using concentration instead of mass) and the gases unit (using the ideal gas law). In <a href="/sch4u-chemistry-tutor-ottawa/">SCH4U</a>, they appear in thermochemistry and equilibrium. Our guide <a href="/is-sch3u-hard/">Is SCH3U hard?</a> explains why this unit is the turning point of Grade 11 Chemistry.</p>"""),
            ("What parents can do", """<ul><li>Ask your teen to say the four steps out loud before starting a question. If they cannot, that is the first thing to practise.</li>
<li>Check that the calculator work and the written work match. Many marks are lost on answers with no steps.</li>
<li>If fractions and ratios feel shaky, fix those first; stoichiometry is mostly ratio reasoning.</li>
<li>Book a free assessment. We check the Grade 9 and 10 skills behind the mole unit and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("What is the easiest way to do stoichiometry?", "Use the same four steps every time: balance the equation, convert to moles, use the mole ratio, convert to the unit asked for. Writing units on every number keeps the setup right."),
            ("How do you find the limiting reagent?", "Convert both reactants to moles, then use the mole ratio to see how much of one is needed to use up the other. The one that runs out first is limiting."),
            ("Why is my percentage yield over 100%?", "Usually because of an error, such as a wet or impure product, or a mistake in the theoretical yield. Recheck the calculation and the lab procedure."),
            ("What grade is stoichiometry taught in Ontario?", "It is a main part of Grade 11 Chemistry (SCH3U), in the Quantities in Chemical Reactions strand, and it is used again in Grade 12 Chemistry."),
        ],
        "related": [("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("Balancing equations", "Guide", "/how-to-balance-chemical-equations/"), ("Is SCH3U hard?", "Guide", "/is-sch3u-hard/"), ("Chemistry", "Tutor in Ottawa", "/chemistry-tutor-ottawa/"), ("Online Chemistry", "Ontario curriculum", "/online-chemistry-tutor-ontario/")],
    },
    {
        "slug": "is-sbi3u-hard", "kind": "guide", "card": "Grade 11 Biology", "published": "2027-01-01",
        "title": "Is SBI3U Hard? Grade 11 Biology Explained for Parents & Students | QueensCoaching",
        "desc": "Is SBI3U (Grade 11 Biology) hard? What is new compared with Grade 10 Science, the five strands and where students get stuck, a worked genetics question, and how to study so it sticks.",
        "h1": "Is SBI3U hard? Grade 11 Biology explained",
        "sub": "A plain-English guide for Ontario parents and students: what changes from Grade 10 Science, which units cause trouble, and how to build study habits that carry into Grade 12.",
        "answer": "SBI3U is not the hardest Grade 11 science for most students, but it surprises many with the amount of vocabulary and the number of systems to learn. Genetics is usually the unit that catches students out, because it adds probability and problem-solving to memorization. Students who review a little each week and practise full written answers tend to do well.",
        "sections": [
            ("What is SBI3U?", """<p>SBI3U is the Ontario Grade 11 Biology course, University Preparation. The prerequisite is Grade 10 academic Science (<a href="/snc2d-grade-10-science-tutor-ottawa/">SNC2D</a>), and it leads to Grade 12 Biology (<a href="/sbi4u-biology-tutor-ottawa/">SBI4U</a>). Along with investigation skills, it has five strands:</p>
<ul><li><strong>Diversity of Living Things</strong>: classification, and the variety of bacteria, protists, fungi, plants and animals</li>
<li><strong>Evolution</strong>: natural selection, the evidence for evolution and how species form</li>
<li><strong>Genetic Processes</strong>: meiosis, Mendelian genetics and genetic technologies</li>
<li><strong>Animals: Structure and Function</strong>: the digestive, respiratory and circulatory systems</li>
<li><strong>Plants: Anatomy, Growth and Function</strong>: plant structures, transport and growth</li></ul>
<p>See the <a href="/sbi3u-biology-tutor-ottawa/">SBI3U course page</a> for how we coach each strand.</p>"""),
            ("What is new compared with Grade 10 Science", """<p><strong>One subject, in depth.</strong> Grade 10 Science spends a few weeks on biology. SBI3U spends a whole course, so each topic goes several levels deeper.</p>
<p><strong>Far more terms.</strong> Students meet hundreds of new words, many of them built from Latin and Greek roots. Learning the roots, such as <em>-cyte</em> (cell) or <em>hetero-</em> (different), makes the rest easier.</p>
<p><strong>Problems, not just facts.</strong> Genetics asks students to predict outcomes, and evolution asks them to explain evidence.</p>
<p><strong>Longer answers.</strong> A test may ask students to compare, explain or justify, and marks are given for clear reasoning, not only for the key word.</p>"""),
            ("Which SBI3U units are hardest?", """<div class="table-wrap"><table class="compare"><thead><tr><th>Strand</th><th>Where students get stuck</th><th>What helps</th></tr></thead><tbody>
<tr><td>Diversity</td><td>Classification terms and the features of each kingdom</td><td>One comparison table, filled in from memory</td></tr>
<tr><td>Evolution</td><td>Explaining natural selection correctly</td><td>Always say what varied, what was selected, and what was inherited</td></tr>
<tr><td>Genetic Processes</td><td>Meiosis stages; Punnett squares with two traits; probability</td><td>Drawing chromosomes; the product rule</td></tr>
<tr><td>Animals</td><td>Linking the three systems; the path of blood and air</td><td>Flow diagrams redrawn without notes</td></tr>
<tr><td>Plants</td><td>Tissues and transport, which feel abstract</td><td>Real plants and labelled cross-sections</td></tr>
</tbody></table></div>"""),
            ("A typical SBI3U genetics question, worked through", """<p>In pea plants, yellow seeds (Y) are dominant over green (y), and round seeds (R) are dominant over wrinkled (r). Two plants that are heterozygous for both traits (YyRr × YyRr) are crossed. What fraction of the offspring is expected to have green, wrinkled seeds? What fraction will be yellow and round?</p>
<ol><li><strong>Treat each trait separately.</strong> For colour, Yy × Yy gives 1/4 YY, 1/2 Yy and 1/4 yy. So P(green) = P(yy) = 1/4, and P(yellow) = 3/4.</li>
<li><strong>Same for shape.</strong> Rr × Rr gives P(wrinkled) = 1/4 and P(round) = 3/4.</li>
<li><strong>Multiply, because the traits are inherited independently.</strong> P(green and wrinkled) = 1/4 × 1/4 = <strong>1/16</strong>.</li>
<li><strong>Same for the dominant pair.</strong> P(yellow and round) = 3/4 × 3/4 = <strong>9/16</strong>.</li>
<li><strong>Check with the classic ratio.</strong> A dihybrid cross gives 9 : 3 : 3 : 1 out of 16. The 9 is yellow-round and the 1 is green-wrinkled. ✓</li></ol>
<p>A full 16-square Punnett square gives the same answer, but the multiplication method is faster and less error-prone on a test. It only works for genes that are inherited independently, which is the case in these questions.</p>"""),
            ("Is SBI3U easier than SCH3U or SPH3U?", """<p>Many students find SBI3U less math-heavy than <a href="/is-sch3u-hard/">Grade 11 Chemistry</a> or Physics, which is why it can feel easier at first. The difficulty shows up later, when several units of detail pile up before the final exam. A student who is strong at calculations but dislikes writing may find SBI3U harder than expected, and the reverse is also true.</p>"""),
            ("How to study for SBI3U", """<ul><li><strong>Learn word roots</strong> in the first week. They unlock many new terms.</li>
<li><strong>Test yourself, do not reread.</strong> Cover the notes and write or draw what you remember, then check.</li>
<li><strong>Use spaced review.</strong> Ten minutes on last week's unit before starting new homework.</li>
<li><strong>Answer in full sentences</strong> with "because" and "which means". That is how written marks are earned.</li>
<li><strong>Do genetics problems by hand</strong> until the steps are automatic.</li></ul>"""),
            ("Why SBI3U matters for Grade 12", """<p>SBI3U is the prerequisite for SBI4U, which many health science, nursing, kinesiology and life science programs require. Grade 12 Biology moves inside the cell and adds more chemistry, so good Grade 11 habits matter. Read <a href="/is-sbi4u-hard/">Is SBI4U hard?</a> for what comes next, and check each program's requirements on its admission page.</p>"""),
            ("What parents can do", """<ul><li>Ask your teen to explain one process, such as how food is digested, without notes. Gaps in the story show what to review.</li>
<li>Look at how written answers were marked on a returned test.</li>
<li>Find out when the genetics unit starts, and offer support before it.</li>
<li>Book a free assessment. We check study habits and the Grade 10 science behind SBI3U, and send a written plan within 24 hours.</li></ul>"""),
        ],
        "faq": [
            ("Is SBI3U hard?", "It is manageable for most students, but the volume of vocabulary and the genetics unit surprise many. Regular review and written-answer practice make the biggest difference."),
            ("What is the hardest unit in SBI3U?", "Genetic Processes, for most students, because it combines meiosis, Punnett squares and probability. Animals: Structure and Function is also demanding because of the amount of detail."),
            ("Do you need SBI3U for SBI4U?", "Yes. SBI3U is the prerequisite for SBI4U. The college course, SBI3C, does not lead to SBI4U in the usual pathway."),
            ("Can you help with SBI3U online or in summer school?", "Yes. We follow the Ontario SBI3U curriculum wherever the course is taken. The credit comes from the student's school."),
        ],
        "related": [("SBI3U", "Grade 11 Biology", "/sbi3u-biology-tutor-ottawa/"), ("Is SBI4U hard?", "Guide", "/is-sbi4u-hard/"), ("Biology", "Tutor in Ottawa", "/biology-tutor-ottawa/"), ("SBI3C", "College Biology", "/sbi3c-college-biology-tutor-ottawa/"), ("Online Biology", "Ontario curriculum", "/online-biology-tutor-ontario/")],
    },
]


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def month_year(iso):
    y, m, _ = iso.split("-")
    return f"{MONTHS[int(m) - 1]} {y}"


def online_courses_html():
    """Every course page, grouped by subject (used on /online-tutoring-ontario/)."""
    groups = [("Math", "M"), ("Chemistry", "SCH"), ("Biology", "SBI"), ("Physics", "SPH"), ("Grade 9–10 Science", "SNC")]
    out = ""
    for name, prefix in groups:
        items = sorted([c for c in COURSES if c["code"].startswith(prefix)], key=lambda c: (c["code"][3], c["code"]))
        if items:
            out += f'<p style="margin:18px 0 8px;font-weight:700">{e(name)}</p><div class="pills">' + "".join(
                f'<a class="pill" href="/{c["slug"]}/"><strong>{e(c["code"])}</strong> {e(c["short"])}</a>' for c in items) + '</div>'
    return out


def online_hubs_html():
    """Every online subject hub and online city page (flag "online": True)."""
    return '<div class="grid" style="margin-top:8px">' + "".join(
        f'<article class="card"><span class="tag">{e(g["card"])}</span><h3>{g["h1"]}</h3><p>{e(g["answer"].split(". ")[0])}.</p>'
        f'<a class="card-link" href="/{g["slug"]}/">Read more →</a></article>' for g in GUIDES if g.get("online")) + '</div>'


PLACEHOLDERS = {"{{ONLINE_COURSES}}": online_courses_html, "{{ONLINE_HUBS}}": online_hubs_html}


def guide_page(g):
    path = f"/{g['slug']}/"
    is_guide = g["kind"] == "guide"
    crumb_mid = ("Parent Guides", "/guides/") if is_guide else tuple(g.get("crumb", ("Courses", "/courses/")))
    secs = ""
    for i, (h, html) in enumerate(g["sections"]):
        for token, fn in PLACEHOLDERS.items():
            if token in html:
                html = html.replace(token, fn())
        secs += f"<h2>{e(h)}</h2>\n{html}\n"
        if i == 1:
            secs += g.get("cta", INLINE_CTA) + "\n"
    faqs = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in g["faq"])
    related = "".join(f'<a class="pill" href="{h}"><strong>{e(a)}</strong> {e(b)}</a>' for a, b, h in g["related"])
    pub = g.get("published", PUBLISHED)
    upd = g.get("updated", pub)
    byline = f'<p class="byline">QueensCoaching parent guide · Updated {month_year(upd)}</p>' if is_guide else ""
    body = f'''<section class="brand">
  {breadcrumb([("Home", "/"), crumb_mid, (g["h1"].replace("&amp;", "&"), None)])}
  <div class="wrap page-hero">
    <p class="eyebrow">{"Parent guide" if is_guide else g.get("eyebrow", "Signature program")}</p>
    <h1>{g["h1"]}</h1>
    <p class="hero-sub">{e(g["sub"])}</p>
    <div class="btn-row"><a class="btn btn-gold" href="/book/">Book Free Assessment</a><a class="btn btn-outline" href="{WA}">WhatsApp us</a></div>
  </div>
</section>

<section class="section"><div class="wrap"><div class="prose">
  {byline}
  <div class="answer-box"><strong>The short answer</strong>{e(g["answer"])}</div>
  {secs}
</div></div></section>

<section class="section alt"><div class="wrap narrow">
  <h2 class="h2" style="margin-bottom:28px">Questions families ask</h2>
  <div class="faq">{faqs}</div>
</div></section>

<section style="padding:48px 0 80px"><div class="wrap">
  <h2 style="margin:0 0 16px;font-size:20px">Related</h2>
  <div class="pills">{related}</div>
</div></section>

{cta_band("Find the gaps before the next test.", "Book a free assessment and get a written plan with a winning strategy within 24 hours. No obligation.")}'''
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]}
    crumbs = crumbs_ld([("Home", "/"), crumb_mid, (g["h1"].replace("&amp;", "&"), path)])
    if is_guide:
        main_ld = {"@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["desc"],
                   "url": SITE + path, "datePublished": pub, "dateModified": upd, "inLanguage": "en-CA",
                   "author": {"@type": "Organization", "name": "QueensCoaching", "url": SITE + "/"},
                   "publisher": {"@type": "Organization", "@id": f"{SITE}/#business", "name": "QueensCoaching", "logo": {"@type": "ImageObject", "url": SITE + "/logo.png"}},
                   "image": SITE + "/og-image.png"}
    else:
        main_ld = {"@context": "https://schema.org", "@type": "Service", "name": g["h1"].replace("&amp;", "&"), "description": g["desc"],
                   "serviceType": g.get("service", "Chemistry tutoring"), "url": SITE + path,
                   "provider": {"@type": ["EducationalOrganization", "LocalBusiness"], "@id": f"{SITE}/#business", "name": "QueensCoaching", "telephone": "+1-613-297-6844"},
                   "areaServed": [{"@type": "City", "name": "Ottawa"}, {"@type": "State", "name": "Ontario"}] if g["slug"].endswith("-ottawa") else [{"@type": "Country", "name": "Canada"}]}
    return shell(g["title"], g["desc"], path, body, ld(main_ld, faq_ld, crumbs), active="Guides" if is_guide else g.get("active", "Courses"))


def guides_index():
    def card(g):
        return (f'<article class="card{"" if g["kind"] == "guide" else " card-feature"}"><span class="tag">{e(g["card"])}</span>'
                f'<h3>{g["h1"]}</h3><p>{e(g["answer"].split(". ")[0])}.</p><a class="card-link" href="/{g["slug"]}/">Read more →</a></article>')
    guides = sorted([g for g in GUIDES if g["kind"] == "guide"], key=lambda g: g.get("published", PUBLISHED), reverse=True)
    hubs = [g for g in GUIDES if g["kind"] == "hub"]
    cards = ("".join(card(g) for g in guides) + '</div><h2 class="h2" style="margin:56px 0 20px">Subject and online tutoring pages</h2><div class="grid">'
             + "".join(card(g) for g in hubs))
    body = f'''<section class="brand">
  {breadcrumb([("Home", "/"), ("Parent Guides", None)])}
  <div class="wrap page-hero">
    <p class="eyebrow">Parent guides</p>
    <h1>Guides to Ontario Grade 9–12 Math &amp; Science</h1>
    <p class="hero-sub">Plain-English answers to the questions Ontario families ask most: which courses are hard, how university admission averages work, how to prepare for exams, and how to help at home.</p>
  </div>
</section>
<section class="section"><div class="wrap"><div class="grid">{cards}</div></div></section>
{cta_band()}'''
    items = [{"@type": "ListItem", "position": i, "url": f'{SITE}/{g["slug"]}/', "name": g["h1"].replace("&amp;", "&")} for i, g in enumerate(GUIDES, 1)]
    return shell("Parent Guides: Ontario Grade 9–12 Math & Science | QueensCoaching",
                 "Plain-English guides for Ontario families: Is SCH3U hard? Is SPH4U hard? How the top 6 average works, how to prepare for January exams, how to choose a tutor, and more, from QueensCoaching.",
                 "/guides/", body, ld({"@context": "https://schema.org", "@type": "ItemList", "itemListElement": items},
                                      crumbs_ld([("Home", "/"), ("Parent Guides", "/guides/")])), active="Guides")


if __name__ == "__main__":
    root = sys.argv[1]
    for g in GUIDES:
        d = os.path.join(root, g["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(guide_page(g))
        print("wrote", g["slug"])
    os.makedirs(os.path.join(root, "guides"), exist_ok=True)
    with open(os.path.join(root, "guides", "index.html"), "w", encoding="utf-8") as f:
        f.write(guides_index())
    print("wrote guides")
