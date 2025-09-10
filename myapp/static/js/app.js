// Validación visual de password en registro
(function() {
  const pw = document.getElementById("pw");
  const help = document.getElementById("pw-help");
  if (pw && help) {
    pw.addEventListener("input", () => {
      const v = pw.value;
      const ok = v.length >= 8 && /[A-Z]/.test(v) && /\d/.test(v);
      help.className = ok ? "ok" : "bad";
    });
  }
  // Evita doble submit básico
  ["form-login","form-register"].forEach(id=>{
    const f = document.getElementById(id);
    if (f) {
      f.addEventListener("submit", ()=> {
        const btn = f.querySelector("button[type=submit]");
        if (btn){ btn.disabled = true; setTimeout(()=>btn.disabled=false, 1500); }
      });
    }
  });
})();
