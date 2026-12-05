for (const form of document.querySelectorAll("form[data-gdr-subject]")) {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const body = [];
    for (const [label, raw] of new FormData(form)) {
      const value = String(raw).trim();
      if (value) body.push(label + ": " + value);
    }
    const subject = encodeURIComponent(form.dataset.gdrSubject);
    const message = encodeURIComponent(body.join("\r\n\r\n"));
    window.location.href = "mailto:gdr@gdrwork.cz?subject=" + subject + "&body=" + message;
  });
}
