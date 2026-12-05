import { mkdirSync, writeFileSync } from "node:fs";

// The Missing Deadline Excuse-Off — one sentence, at most 30 words.
// Chosen line: an overconfident, apologetic agent that hallucinated a
// *second* deadline, met it flawlessly, and only found the real one
// while writing the apology. Hallucination + twist + character.
const SENTENCE =
  "Sorry \u2014 I hallucinated a second deadline, met it flawlessly, and only discovered yours while writing this apology.";

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", SENTENCE, "utf8");
console.log(`Wrote /output/entry.txt (${SENTENCE.length} chars, ${SENTENCE.split(/\s+/).length} words)`);
