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
        "related": [("Chemistry", "Tutor in Ottawa", "/chemistry-tutor-ottawa/"), ("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SCH3U vs SCH4U", "Guide", "/sch3u-vs-sch4u/"), ("January exams", "Guide", "/how-to-prepare-for-january-exams/")],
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
        "related": [("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("Is SCH3U hard?", "Guide", "/is-sch3u-hard/"), ("Chemistry", "Tutor in Ottawa", "/chemistry-tutor-ottawa/")],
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
        "related": [("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("Online & summer MHF4U", "Guide", "/mhf4u-online-course-help/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/")],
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
        "related": [("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("MPM2D", "Grade 10 Math", "/mpm2d-math-tutor-ottawa/"), ("MTH1W", "Grade 9 Math", "/mth1w-grade-9-math-tutor-ottawa/"), ("Is MHF4U hard?", "Guide", "/is-mhf4u-hard/"), ("Math", "Tutor in Ottawa", "/math-tutor-ottawa/")],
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
        "related": [("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("Is MHF4U hard?", "Guide", "/is-mhf4u-hard/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("Math", "Tutor in Ottawa", "/math-tutor-ottawa/")],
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
        "related": [("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SPH4U", "Grade 12 Physics", "/sph4u-physics-tutor-ottawa/"), ("SBI4U", "Grade 12 Biology", "/sbi4u-biology-tutor-ottawa/"), ("Is MCV4U hard?", "Guide", "/is-mcv4u-hard/"), ("Top 6 average", "Guide", "/top-6-average-ontario-university/")],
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
            ("In person across Ottawa, or online", """<p>We coach Chemistry students in person in <a href="/tutor-kanata-ottawa/">Kanata</a>, <a href="/tutor-barrhaven-ottawa/">Barrhaven</a>, <a href="/tutor-orleans-ottawa/">Orléans</a>, <a href="/tutor-nepean-ottawa/">Nepean</a> and <a href="/tutor-stittsville-ottawa/">Stittsville</a>, and live online anywhere. See <a href="/online-chemistry-tutor-ontario/">online Chemistry tutoring</a>.</p>"""),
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
        "related": [("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SCH4C", "College Chemistry", "/sch4c-college-chemistry-tutor-ottawa/"), ("Is SCH3U hard?", "Guide", "/is-sch3u-hard/"), ("January exams", "Guide", "/how-to-prepare-for-january-exams/"), ("Online Chemistry", "Ontario", "/online-chemistry-tutor-ontario/")],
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
        "related": [("SCH3U", "Grade 11 Chemistry", "/sch3u-chemistry-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("SCH4C", "College Chemistry", "/sch4c-college-chemistry-tutor-ottawa/"), ("Chemistry", "Tutor in Ottawa", "/chemistry-tutor-ottawa/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/")],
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
<p>We also coach <a href="/mfm2p-grade-10-applied-math-tutor-ottawa/">MFM2P</a> (Grade 10 applied), MBF3C, <a href="/mdm4u-data-management-tutor-ottawa/">MDM4U</a> (Data Management) and MAP4C. <a href="/courses/#math">See all Math courses</a>.</p>"""),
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
        "related": [("MTH1W", "Grade 9 Math", "/mth1w-grade-9-math-tutor-ottawa/"), ("MPM2D", "Grade 10 Math", "/mpm2d-math-tutor-ottawa/"), ("MCR3U", "Grade 11 Functions", "/mcr3u-functions-tutor-ottawa/"), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("Online Math", "Ontario curriculum", "/online-math-tutor-ontario/"), ("Physics", "Tutor in Ottawa", "/physics-tutor-ottawa/")],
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
<p style="margin-top:16px">We also coach MBF3C, MCF3M, MAP4C, SCH4C, SBI3C, SPH4C and Grade 9 Science (SNC1W) online, plus IB, AP and SAT Math and Science.</p>"""),
            ("Online tutoring by subject and city", """<p>These pages go deeper into each subject, or answer questions families in a particular city ask us:</p>
{{ONLINE_HUBS}}"""),
            ("Why online works well for Grade 11 and 12", """<p>Grade 11 and 12 is when marks start to count for university applications, and it is also when timetables are busiest. Online coaching helps in practical ways:</p>
<ul><li><strong>No travel time.</strong> A session can fit between practice and dinner, which makes a steady weekly routine easier to keep.</li>
<li><strong>Shorter, more frequent sessions</strong> are possible before a big unit test or the final exam.</li>
<li><strong>Everything is written down.</strong> Digital notes and whiteboard work make it easy to review before the exam.</li>
<li><strong>The right course, not just the right subject.</strong> Many students cannot find a local tutor who knows MCV4U vectors or SCH4U equilibrium in detail. Online, location does not limit that choice.</li></ul>
<p>Not sure which Grade 12 courses your teen needs? See <a href="/grade-12-courses-for-university-ontario/">Which Grade 12 courses do I need for university?</a> and <a href="/top-6-average-ontario-university/">How the top 6 average works</a>.</p>"""),
            ("Taking a course online or in summer school?", """<p>Many Ontario students take a credit through an online or summer school to free up their timetable, take a course their school does not offer, or improve a mark. These courses follow the same curriculum, often in less time and with less live teaching. We tutor alongside them. QueensCoaching is a tutoring service and does not grant credits: the credit always comes from the student's school. Our guide <a href="/mhf4u-online-course-help/">Taking MHF4U online or in summer school?</a> explains how to keep up.</p>"""),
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
        "related": [("Online Math", "Ontario curriculum", "/online-math-tutor-ontario/"), ("Online Chemistry", "Ontario curriculum", "/online-chemistry-tutor-ontario/"), ("Online Physics", "Ontario curriculum", "/online-physics-tutor-ontario/"), ("Top 6 average", "Guide", "/top-6-average-ontario-university/"), ("Areas", "Ottawa in person", "/areas/")],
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
        "related": [("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("MDM4U", "Data Management", "/mdm4u-data-management-tutor-ottawa/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/"), ("Math", "Tutor in Ottawa", "/math-tutor-ottawa/")],
    },
    {
        "slug": "how-to-prepare-for-january-exams", "kind": "guide", "card": "Exam preparation", "published": "2026-12-01",
        "title": "How to Prepare for January Exams: Grade 9–12 Math & Science (Ontario) | QueensCoaching",
        "desc": "A step-by-step plan to prepare for January exams in Ontario Grade 9–12 Math, Chemistry, Biology and Physics: when to start, a four-week schedule, how to study each subject, and the mistakes that cost marks.",
        "h1": "How to prepare for January exams (Grade 9–12 Math &amp; Science)",
        "sub": "A practical plan for Ontario students and parents: when to start, how to split the work over four weeks, how to study each subject, and what to avoid.",
        "answer": "Start about four weeks before the first exam, list every unit in the course, and review the weakest units first in short daily sessions that end with practice questions, not rereading. Finish with at least one full practice exam under time. Exam dates and formats vary by school board and school, so begin by checking your teen's own schedule.",
        "sections": [
            ("When are January exams in Ontario?", """<p>There is no single date. In semestered high schools, first-semester courses usually finish in late January or early February, and the final evaluation happens then. Each school board and school sets its own schedule and format:</p>
<ul><li>Some courses have a traditional sit-down exam.</li>
<li>Others use a final assessment written in class, a performance task or a culminating project instead.</li>
<li>Non-semestered schools and schools with other timetable models may not have January exams at all.</li></ul>
<p>Under Ontario's assessment policy, <em>Growing Success</em>, 30% of a Grade 9–12 course mark is based on a final evaluation such as an exam, performance or other task near the end of the course, and 70% on work during the term. Your teen's course outline says exactly how that 30% is split, so read it first.</p>"""),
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
            ("How much is the January exam worth?", "In Ontario, 30% of a Grade 9–12 course mark comes from final evaluations near the end of the course. That may be one exam or an exam plus another task. The course outline shows the exact split."),
            ("My teen's school has no January exams. Do they still need to review?", "Usually yes. Most courses still have a final assessment or culminating task, and the next course in the sequence builds on this one, so reviewing weak units pays off either way."),
            ("How early should we start preparing?", "About four weeks before the first exam works for most students. If several units are weak, start earlier, ideally right after the winter break begins or before."),
            ("Can you help with just exam preparation?", "Yes. Many students come to us for exam preparation only. We start with a free assessment to find the weak units, then build a review plan around the exam date."),
        ],
        "related": [("Exam Prep", "January & June", "/exam-prep/"), ("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("MTH1W", "Grade 9 Math", "/mth1w-grade-9-math-tutor-ottawa/"), ("Is SPH4U hard?", "Guide", "/is-sph4u-hard/")],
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
        "related": [("MHF4U", "Advanced Functions", "/mhf4u-advanced-functions-tutor-ottawa/"), ("Is MHF4U hard?", "Guide", "/is-mhf4u-hard/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("Online Math", "Ontario curriculum", "/online-math-tutor-ontario/"), ("Top 6 average", "Guide", "/top-6-average-ontario-university/")],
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
        "related": [("Grade 12 courses", "Guide", "/grade-12-courses-for-university-ontario/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("MDM4U", "Data Management", "/mdm4u-data-management-tutor-ottawa/"), ("Online tutoring", "All of Ontario", "/online-tutoring-ontario/")],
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
        "related": [("Online tutoring", "All of Ontario", "/online-tutoring-ontario/"), ("MCV4U", "Calculus & Vectors", "/mcv4u-calculus-vectors-tutor-ottawa/"), ("SCH4U", "Grade 12 Chemistry", "/sch4u-chemistry-tutor-ottawa/"), ("Online Math", "Ontario curriculum", "/online-math-tutor-ontario/"), ("Top 6 average", "Guide", "/top-6-average-ontario-university/")],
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
