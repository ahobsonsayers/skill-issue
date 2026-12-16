# AI writing patterns

The catalog behind [unslop](../SKILL.md). Read it when the text is longer than a paragraph, or when one pass leaves it sounding like a model wrote it.

A pattern is a suspicion, not a rule. A single short sentence, one em dash or one "robust" proves nothing. Act on a clear tell on its own, such as a chatbot wrapper. Act on a weak one only when it clusters with another, or when the shape hides the point.

Every Before and After pair keeps the same facts. Where the Before has no number, the After has none. The pairs show the shape of an edit, not new information.

Each entry has a **before** and **after** in the job-queue domain, and a **keep** case where the same shape is correct.

## Contents

- A. Staging instead of stating
- B. Rhythm by rule
- C. Inflation and borrowed authority
- D. Formatting by rule
- E. Chat residue and leftovers
- F. Document shape
- Sources

## A. Staging instead of stating

### 1. Not X but Y

**Look for:** "not just X, but Y", "less X, more Y", "rather than simply", "no guessing", a denial in one sentence and a correction in the next.

**Fix:** cut the half nobody claimed. Keep a real correction where both halves carry a fact.

**Before:** "Retries are not just a safety net. They are a promise that your job will finish."

**After:** "Retries give a failed job another chance to finish."

**Keep:** "We did not lose the jobs. We lost the payloads." Both halves tell the reader something.

### 2. One-line closers and dramatic fragments

**Look for:** "That is the real win", "Let that sink in", "This matters because", a closing "Overall" or "Ultimately", and a run of tiny sentences that ends in a verdict.

**Fix:** end on the fact. Delete the verdict that repeats the paragraph. Do not write a new moral in its place.

**Before:** "The worker crashed. Then it crashed again. And again. Three times in ten minutes. That is the cost of silent retries."

**After:** "The worker crashed three times in ten minutes."

**Keep:** "The job failed. It retried. It failed again." The rhythm is the point: it shows a loop.

### 3. Sayings that sound deep

**Look for:** "at its core", "what really matters", "the deeper issue", "the currency of", "the architecture of".

**Fix:** if the metaphor makes an unfamiliar idea easier, keep it. If it makes an ordinary claim sound profound, say what happened.

**Before:** "At its core, a queue is a promise. It is the currency of trust between services."

**After:** "A queue holds a job until a worker takes it. If the worker dies, the job goes back."

### 4. Staged run-up

**Look for:** "I am thrilled to announce", "Let's dive in", "Here's the thing", "Here is what you need to know", "the part worth sharing".

**Fix:** cut the announcement and start with the point. Name the thing a vague "the part" points to.

**Before:** "Here is what you need to know. The timeout is now 60 seconds. The part nobody tells you? A longer timeout holds a worker for longer."

**After:** "The timeout is now 60 seconds. A longer timeout holds a worker for longer."

### 5. Arguing with no one

**Look for:** "I am not saying", "don't get me wrong", "some might say", "a tempting approach would be", an objection nobody raised.

**Fix:** keep a real tradeoff or an objection the writer answers. Delete the invented opponent.

**Before:** "I am not saying retries are bad. Some might say they hide bugs. The real question is whether a failed job should run again."

**After:** "A failed job runs again only when the error is retryable. A bad payload fails the same way every time."

### 6. Wh-opener self-Q&A

**Look for:** "Why does this matter? Because", "What does this mean for your jobs?", "Why should you care?"

**Fix:** answer the question in a statement. The reader did not ask it.

**Before:** "Why does this matter? Because a stuck job blocks the queue behind it."

**After:** "A stuck job blocks the queue behind it."

## B. Rhythm by rule

### 7. Forced triads

**Look for:** three items where two carry the meaning and the third completes the sound. "Fast, reliable and scalable." Also a paragraph pattern: example, imagined benefit, lesson.

**Fix:** test each item for a distinct fact. Cut the one that only completes the rhythm. Keep three real items and their order.

**Before:** "The new worker pool is faster, more reliable and more scalable. A batch now takes 40 seconds instead of 90."

**After:** "A batch now takes 40 seconds instead of 90."

**Keep:** "Every job needs a payload, a priority and a timeout." Three required fields.

### 8. Repeated sentence openings

**Look for:** consecutive sentences that start the same way. "The worker checks the job. The worker claims the job. The worker runs the job."

**Fix:** combine them, or start with the action. Keep a deliberate anaphora.

**Before:** "The worker checks the queue. The worker claims a job. The worker updates the status."

**After:** "The worker checks the queue, claims a job and updates its status."

**Keep:** "It retries. It backs off. It tries again." The repetition shows the loop.

### 9. Dashes as the universal connector

**Look for:** em dashes or en dashes joining clause after clause. A double hyphen used as a dash counts.

**Fix:** name the relationship with words, or use a comma or full stop. Keep a deliberate pause. Never touch a dash inside a quote.

**Before:** "The timeout was raised — from 30 to 60 seconds — and the queue slowed — because every worker now holds a job longer."

**After:** "The timeout went from 30 to 60 seconds. The queue slowed because every worker holds a job longer."

**Keep:** "I was going to raise the timeout — then I saw the worker count." The pause is the joke.

### 10. Stacked qualifiers

**Look for:** "could potentially", "might arguably", "it could be said that", two hedges on one claim.

**Fix:** keep one hedge with the real degree of uncertainty. Keep legal, medical, security and scientific qualifiers exactly.

**Before:** "It could potentially be argued that the retry limit might be too low."

**After:** "The retry limit may be too low."

**Keep:** "This change may cause a job to run twice." The hedge is the warning.

### 11. Passive voice and missing subjects

**Look for:** "was rejected", "may be submitted", "an error was made", an actor the sentence hides.

**Fix:** name the actor when the text knows it and the actor matters. Keep the passive when the actor is unknown or irrelevant.

**Before:** "Your job was rejected by the scheduler, and a new job may be submitted."

**After:** "The scheduler rejected your job. You can submit it again."

**Keep:** "The job was cancelled at 14:02." Nobody knows by whom.

### 12. Uniform rhythm and staccato runs

**Look for:** every sentence about the same length, or a run of one-line paragraphs. Both read as a template, not a person.

**Fix:** vary the sentence length where the meaning varies. Merge short lines that belong together. Keep staccato in social copy or where the writer uses it on purpose.

**Before:** "The queue is full. The workers are busy. The jobs are waiting. The latency is rising."

**After:** "The queue is full and every worker is busy, so jobs wait longer."

**Keep:** a status page: "Queue: degraded. Workers: 8 of 12. Jobs: waiting." Each line is a field.

### 13. Connective openers and signposts

**Look for:** paragraphs that open with "However", "Moreover", "Additionally", "Furthermore", and documents that signpost every move: "First", "Next", "Finally", "In this section".

**Fix:** open on the paragraph's own claim. Keep a connective that carries a real turn.

**Before:** "Moreover, the retry limit is now 3. Additionally, the backoff starts at 1 second. Furthermore, the timeout is 60 seconds."

**After:** "The retry limit is 3. Backoff starts at 1 second and the timeout is 60 seconds."

**Keep:** "However, a 5xx error retries. A 4xx error does not." The contrast is the content.

## C. Inflation and borrowed authority

### 14. Overused AI words

**Look for:** clusters of "delve", "crucial", "robust", "seamless", "leverage", "landscape", "pivotal", "testament", "tapestry", "underscore", "showcase", "quietly", "meaningful", "intricate".

**Fix:** replace empty praise with detail. Keep a precise technical term, or a word the writer uses plainly.

**Before:** "We delved into the intricate retry landscape and changed the limit to 3, with backoff from 1s."

**After:** "We changed the retry limit to 3, with backoff from 1s."

**Keep:** "The lock is held quietly, without a busy loop." Here "quietly" describes behaviour.

### 15. Inflated significance

**Look for:** an ordinary change called a milestone, a pivotal moment, a game changer, an enduring legacy. Also a claim that success is automatic.

**Fix:** state the change and its measured effect. Keep real awards, results and the writer's own judgement.

**Before:** "The new timeout marks a pivotal moment for the queue and a testament to our reliability work."

**After:** "The timeout is now 60 seconds, up from 30."

**Keep:** "This is the first release where no job was lost in a week." A real first.

### 16. Vague connection or association

**Look for:** "associated with", "connected to", "linked to", "involved in", when the text knows the actual relationship.

**Fix:** name the relationship. If the text only knows an association, say that.

**Before:** "The latency increase is associated with the new batch size, which went from 10 to 50. The p99 latency went from 300 to 900 ms."

**After:** "The batch size went from 10 to 50, and p99 latency went from 300 to 900 ms."

### 17. Shallow -ing phrases

**Look for:** a sentence that ends by interpreting its own fact: "highlighting", "underscoring", "reflecting", "symbolizing", "showcasing", "ensuring", "empowering".

**Fix:** keep a real consequence. Delete the interpretation the fact does not support.

**Before:** "The timeout is now 60 seconds, ensuring reliability and empowering teams to run longer jobs."

**After:** "The timeout is now 60 seconds, so a job that needs 45 seconds can finish."

### 18. Sales language

**Look for:** "breathtaking", "nestled", "groundbreaking", "must-have", "unbeatable", "world-class", "state-of-the-art", "hidden gem".

**Fix:** say what the reader gets. Keep a pitch's real offer and call to action.

**Before:** "Our world-class scheduler offers an unbeatable way to manage your jobs."

**After:** "The scheduler retries a failed job up to 3 times and reports the last error."

### 19. Borrowed authority

**Look for:** "experts say", "studies show", "research indicates", "many teams", a list of names standing in for an argument.

**Fix:** name the source and what it said, if the text knows. Otherwise cut the appeal. Keep a real citation, audience figure or credit.

**Before:** "Experts say retries are essential for reliable job queues."

**After:** "A failed job with a 5xx error retries up to 3 times."

**Keep:** "The PostgreSQL documentation recommends a bounded retry loop." A real source.

### 20. Avoiding is, are and has

**Look for:** "serves as", "stands as", "boasts", "features", "represents", where a plain verb says the same.

**Fix:** use "is", "are" or "has" when the meaning is the same. Keep a verb that carries a temporary role or an action.

**Before:** "The queue serves as the entry point and boasts three priorities."

**After:** "The queue is the entry point. It has three priorities."

### 21. Business jargon

**Look for:** "deep dive", "move the needle", "low-hanging fruit", "circle back", "leverage synergies", "navigate challenges", "align stakeholders".

**Fix:** say the action and the object. Keep a term the team uses as a real name.

**Before:** "We need to deep dive into the retry issue and align on next steps."

**After:** "We need to find which worker retries twice and decide who fixes it."

### 22. False agency

**Look for:** "the numbers speak for themselves", "the data tells a story", "the queue wants", "the system decides", when a person or a rule does the acting.

**Fix:** name the actor or the rule.

**Before:** "The data tells a clear story: our survey shows users love faster retries."

**After:** "In our survey, users said they prefer faster retries."

### 23. Emphasis crutches

**Look for:** "Full stop.", "Let that sink in.", "Make no mistake.", "Read that again.", "This cannot be overstated.", "The stakes are real."

**Fix:** delete the crutch. The sentence before it already carries the weight.

**Before:** "A lost job cannot be recovered. Let that sink in."

**After:** "A lost job cannot be recovered. The queue has no backup."

## D. Formatting by rule

### 24. Bold as decoration

**Look for:** bold on every noun or verb, bold used for stress rather than structure.

**Fix:** remove emphasis that only decorates. Keep a label that helps the reader compare, a warning, or a definition a newcomer needs.

**Before:** "Your **job** will **retry** up to **3** times. The **payload** stays the **same**."

**After:** "Your job retries up to 3 times. The payload stays the same."

**Keep:** "**Retryable:** a 5xx error. **Not retryable:** a bad payload." The labels do work.

### 25. Decorative headings and emoji

**Look for:** heading after heading with an emoji, ornamental separators, a title that repeats the section name, Title Case in a publication that uses sentence case.

**Fix:** make the heading help someone find the section. Remove decoration. Keep a symbol that carries status or fits the writer's voice.

**Before:** "## 🚀 The Exciting Retry Update"

**After:** "## Retry changes"

### 26. Bold-label listicles

**Look for:** a list where every item is a bold label and a fragment, standing in for prose. Common in release notes and docs written by a model.

**Fix:** turn the list into prose when the labels only repeat the items. Keep the list in reference docs where a reader scans for a key.

**Before:**
"- **Retries:** Retries now back off.
- **Timeout:** The timeout is 60 seconds.
- **Payload:** The payload limit is 256 KB."

**After:** "Retries now back off, the timeout is 60 seconds, and the payload limit is 256 KB."

**Keep:** a reference table or a parameter list. A reader scans those.

### 27. Slogan fragments and headline cadence

**Look for:** a standalone line in slogan shape: "Four presets, one input.", "Ship faster. Break less.", three or more short-line headers in one document.

**Fix:** make the line a sentence, or fold it into the paragraph. Keep a real tagline the writer chose.

**Before:** "One queue. Every job. Zero surprises."

**After:** "One queue handles every job."

### 28. Heading repeated in the first sentence

**Look for:** under "Retries", a first sentence that says "Retries matter." or "Retry behaviour is important."

**Fix:** start with a fact the heading does not give.

**Before:** "## Timeout\n\nThe timeout is important. It is now 60 seconds."

**After:** "## Timeout\n\nA job that runs longer than 60 seconds is cancelled and retried."

### 29. Curly quotation marks

**Look for:** typographic quotes and apostrophes in plain text, or a mix of both styles.

**Fix:** follow the target format. Never change the marks inside a direct quote. This one is weak alone.

## E. Chat residue and leftovers

### 30. Chatbot residue

**Look for:** "Great question!", "Certainly!", "You're absolutely right", "I hope this helps", "Let me know if you'd like me to go deeper", "As an AI language model".

**Fix:** delete the wrapper. Keep a real request or sign-off in correspondence.

**Before:** "Great question! Jobs retry up to 3 times. I hope this helps!"

**After:** "Jobs retry up to 3 times."

**Keep:** "Let me know by noon if you can take the on-call shift." A real request.

### 31. Knowledge-limit disclaimers and guesses

**Look for:** "as of my knowledge cutoff", "information about X is limited", "this suggests that", a guess dressed as a finding.

**Fix:** state the gap or the source limit if it matters. Delete the guess about motives. Delete the whole sentence if the gap is irrelevant.

**Before:** "Little is known about why the first worker failed, suggesting a memory leak."

**After:** "The first worker failed at 14:02. The log ends there."

### 32. Writing about the document

**Look for:** "the table below compares", "this section will cover", "compiled from", "was added to replace".

**Fix:** cut narration about the document. Keep provenance and a method needed to reproduce a result.

**Before:** "The table below presents the retry settings. As you can see, the timeout doubled."

**After:** "The timeout doubled, from 30 to 60 seconds."

### 33. Re-explaining what the reader knows

**Look for:** a reply that restates the question, the context, or a decision the reader already made. "As you know" and "As we discussed".

**Fix:** lead with the answer or the decision. Keep the evidence the reader asked for and the next step.

**Before:** "As you know, we agreed to test a 60 second timeout. The results are in. We ran 10,000 jobs. 99.4% finished under 60 seconds. So yes, we can ship."

**After:** "Yes, ship it. 99.4% of 10,000 jobs finished under 60 seconds."

### 34. Reasoning-chain leaks

**Look for:** "Let me think step by step", "Breaking this down", "Here is my thought process", "First, I will consider".

**Fix:** keep the conclusion and the evidence. Delete the narration of how the model got there.

**Before:** "Let me think step by step. First, the timeout. Second, the retries. So the job can take 180 seconds."

**After:** "A job can run for 180 seconds: 3 retries at a 60 second timeout."

## F. Document shape

### 35. Recap loops and moralizing codas

**Look for:** an intro that lists three points, a body that repeats them, and a close that lists them again. A last line that says what the piece teaches: "Ultimately, this reminds us that reliability matters."

**Fix:** cut the recap and the coda. End on the last fact or the next step.

**Before:** "We changed three things: retries, timeout and payload. The retry limit is 3. The timeout is 60 seconds. The payload limit is 256 KB. Ultimately, reliable queues are built on small changes."

**After:** "The retry limit is 3, the timeout is 60 seconds and the payload limit is 256 KB."

### 36. Outline-following and preview fulfillment

**Look for:** body paragraphs in the same order as the intro's list, and headings that repeat the intro's words. The document feels generated from its own outline.

**Fix:** let each section follow its own claim. Merge sections that only exist to match the intro.

### 37. Paragraph-role templating

**Look for:** every paragraph opens with a discourse cue, then a claim, then an example, then a lesson. The roles rotate like a template.

**Fix:** vary the shape. Some paragraphs can be one sentence. Some can open on the example.

### 38. Macro tells

**Look for:** manufactured balance ("on one hand ... on the other hand" with no real disagreement), a redemption arc that ends in a lesson, every emotion at the same temperature, and a point explained twice in case the reader missed it.

**Fix:** keep a real opposing view. Cut the arc. Let the facts carry the feeling. Say the point once.

The last three are judgement calls. A scanner cannot tell a genuine opposing view from a manufactured one.

## Sources

Adapted from [blader/humanizer](https://github.com/blader/humanizer) and [theclaymethod/unslop](https://github.com/theclaymethod/unslop), both MIT. Examples are original and fictional.
