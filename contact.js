for (const form of document.querySelectorAll("form[data-gdr-subject]")) {
  form.addEventListener("invalid", (event) => {
    const field = event.target;
    if (field.validity.valueMissing) {
      field.setCustomValidity("Bitte füllen Sie dieses Pflichtfeld aus.");
    } else if (field.type === "email" && field.validity.typeMismatch) {
      field.setCustomValidity("Bitte geben Sie eine gültige E-Mail-Adresse ein.");
    } else if (field.type === "date" && field.validity.badInput) {
      field.setCustomValidity("Bitte geben Sie ein gültiges Datum ein.");
    }
  }, true);
  for (const eventName of ["input", "change"]) {
    form.addEventListener(eventName, (event) => {
      if (typeof event.target.setCustomValidity === "function") event.target.setCustomValidity("");
    });
  }
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const body = [];
    for (const [label, raw] of new FormData(form)) {
      const value = String(raw).trim();
      if (value) {
        const displayed = form.elements.namedItem(label)?.type === "date"
          ? value.split("-").reverse().join(".") : value;
        body.push(label + ": " + displayed);
      }
    }
    const subject = encodeURIComponent(form.dataset.gdrSubject);
    const message = encodeURIComponent(body.join("\r\n\r\n"));
    window.location.href = "mailto:gdr@gdrwork.cz?subject=" + subject + "&body=" + message;
  });
}
