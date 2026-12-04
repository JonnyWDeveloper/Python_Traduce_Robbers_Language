const consonants = new Set("bcdfghjklmnpqrstvwxzBCDFGHJKLMNPQRSTVWXZ");
const vowels = new Set("aeiouyåäöAEIOUYÅÄÖ");
const words = text => text.match(/[^\u0009-\u000d\u001c-\u0020\u0085\u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000]+/gu) ?? [];

export const languages = {
  st: text => text.split(" ").map(word => {
    const letters = Array.from(word);
    return letters.length > 1 && letters.every(c => consonants.has(c) || vowels.has(c))
      ? letters.join("*") : word;
  }).join(" "),
  vi: text => Array.from(text, c => vowels.has(c) ? " " : c).join(""),
  ro: text => Array.from(text, c => consonants.has(c) ? `${c}o${c}` : c).join(""),
  sv: text => {
    const chars = Array.from(text);
    let result = "";
    for (let i = 0; i < chars.length; i++) {
      result += chars[i];
      if (consonants.has(chars[i]) && i + 2 < chars.length &&
          chars[i + 1].toLowerCase() === "o" &&
          chars[i + 2].toLowerCase() === chars[i].toLowerCase()) {
        i += 2;
      }
    }
    return result;
  },
  be: text => words(text).map(word => {
    const chars = Array.from(word);
    const index = chars.findIndex(c => vowels.has(c));
    return index < 0 ? word : chars.slice(0, index + 1).join("").repeat(3);
  }).join(" "),
  al: text => words(text).map(word => {
    const chars = Array.from(word);
    const index = chars.findIndex(c => vowels.has(c));
    return index < 0 ? `${word}all` : `${chars.slice(index).join("")}${chars.slice(0, index).join("")}all`;
  }).join(" "),
  fi: text => words(text).map(word => {
    const chars = Array.from(word);
    const index = chars.findIndex(c => vowels.has(c));
    return index < 0 ? `fi${word}kon` : `fi${chars.slice(index + 1).join("")}${chars.slice(0, index + 1).join("")}kon`;
  }).join(" "),
};
