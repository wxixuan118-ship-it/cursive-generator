(() => {
  const tool = document.querySelector("[data-cursive-samples]");
  if (!tool) return;

  const input = tool.querySelector("input");
  const results = tool.querySelector("[data-cursive-results]");
  const status = tool.querySelector("[data-copy-status]");
  const numbers = tool.dataset.cursiveSamples === "numbers";
  const styles = numbers
    ? [["Sans-serif digits", 0x1d7e2], ["Bold digits", 0x1d7ec], ["Double-struck digits", 0x1d7d8]]
    : [["Script", 0x1d49c, 0x1d4b6], ["Bold Script", 0x1d4d0, 0x1d4ea]];
  const scriptExceptions = { B: "ℬ", E: "ℰ", F: "ℱ", H: "ℋ", I: "ℐ", L: "ℒ", M: "ℳ", R: "ℛ", e: "ℯ", g: "ℊ", o: "ℴ" };

  function render() {
    status.textContent = "";
    results.replaceChildren();
    for (const [label, upperOrDigits, lower] of styles) {
      const text = input.value.replace(numbers ? /[0-9]/g : /[A-Za-z]/g, (character) => {
        if (numbers) return String.fromCodePoint(upperOrDigits + Number(character));
        if (label === "Script" && scriptExceptions[character]) return scriptExceptions[character];
        const code = character.charCodeAt(0);
        return String.fromCodePoint(code < 97 ? upperOrDigits + code - 65 : lower + code - 97);
      });
      const row = document.createElement("div");
      const name = document.createElement("strong");
      const output = document.createElement("output");
      const button = document.createElement("button");
      name.textContent = label;
      output.textContent = text;
      button.type = "button";
      button.textContent = "Copy";
      button.setAttribute("aria-label", "Copy " + label);
      button.disabled = !text;
      button.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(text);
          status.textContent = label + " copied.";
        } catch {
          status.textContent = "Select the preview text to copy it manually.";
        }
      });
      row.append(name, output, button);
      results.append(row);
    }
  }

  input.addEventListener("input", render);
  render();
})();
