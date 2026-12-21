/* Rawan Law (RLAC) site script: mobile menu, footer year, contact form. */
{
  const WA_NUMBER = '923339332705';
  // Free form service: FormSubmit (no account needed). The first message sends an
  // activation email to this inbox; click "Activate" once and later messages arrive.
  const FORM_ENDPOINT = 'https://formsubmit.co/ajax/rawanlaw.info@gmail.com';

  const menu = document.querySelector('.menu');
  const nav = document.getElementById('nav');
  if (menu && nav) {
    menu.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      menu.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  for (const y of document.querySelectorAll('.year')) y.textContent = new Date().getFullYear();

  const form = document.getElementById('contact-form');
  if (form) {
    const status = document.getElementById('form-status');
    const btn = form.querySelector('button[type=submit]');
    const show = (cls, msg) => { status.className = 'status ' + cls; status.textContent = msg; };
    const val = id => (document.getElementById(id)?.value || '').trim();

    const waText = () => {
      const parts = ['Assalam-o-Alaikum, I am contacting Rawan Law (RLAC) through the website.'];
      if (val('f-name')) parts.push('Name: ' + val('f-name'));
      if (val('f-topic')) parts.push('Subject: ' + val('f-topic'));
      if (val('f-message')) parts.push(val('f-message'));
      return parts.join('\n');
    };
    const waBtn = document.getElementById('wa-send');
    if (waBtn) waBtn.addEventListener('click', () => {
      waBtn.href = 'https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(waText());
    });

    form.addEventListener('submit', async e => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      if (form.querySelector('[name=_honey]').value) return;
      btn.disabled = true;
      show('wait', 'Sending your message...');
      const data = {
        name: val('f-name'), email: val('f-email'), phone: val('f-phone'),
        city: val('f-city'), subject_area: val('f-topic'), message: val('f-message'),
        _subject: 'Website enquiry: ' + (val('f-topic') || 'General'),
        _template: 'table', _captcha: 'false', _replyto: val('f-email')
      };
      try {
        const res = await fetch(FORM_ENDPOINT, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify(data)
        });
        const out = await res.json().catch(() => ({}));
        if (!res.ok || out.success === 'false' || out.success === false) throw new Error(out.message || 'Send failed');
        form.reset();
        show('ok', 'Thank you. Your message has been sent and we will reply by email or phone. For anything urgent, please message us on WhatsApp.');
      } catch (err) {
        show('err', 'Sorry, the message could not be sent from this page. Please use the WhatsApp button below, or email rawanlaw.info@gmail.com.');
      } finally {
        btn.disabled = false;
      }
    });
  }
}
