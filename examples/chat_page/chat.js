const messages = document.getElementById("messages");
const form = document.getElementById("form");
const question = document.getElementById("question");
const send = document.getElementById("send");

function show(text, who) {
  const p = document.createElement("p");
  p.className = who;
  p.textContent = text;          // never innerHTML: the text could contain harmful code
  messages.append(p);
  return p;
}

async function ask(text) {
  const reply = show("...", "them");
  send.disabled = true;          // one question at a time
  try {
    const answer = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    if (!answer.ok) {
      const problem = await answer.json();
      throw new Error(typeof problem.detail === "string" ? problem.detail : "That question didn't work.");
    }
    reply.textContent = "";
    const reader = answer.body.pipeThrough(new TextDecoderStream()).getReader();
    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      reply.textContent += value;     // each piece appears as soon as it arrives
    }
  } catch (error) {
    reply.className = "trouble";
    reply.textContent = error instanceof TypeError ? "No connection. Try again." : error.message;
  } finally {
    send.disabled = false;
    question.focus();
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();        // don't reload the page
  const text = question.value.trim();
  if (!text) return;
  show(text, "me");
  question.value = "";
  ask(text);
});
