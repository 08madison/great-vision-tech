/* Great Vision — accessible, browser-only interactions. No backend submission. */
'use strict';
document.addEventListener('DOMContentLoaded', () => {
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('.nav-links');
  function closeNav(returnFocus = false) {
    if (!toggle || !nav) return;
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Open navigation');
    nav.classList.remove('open');
    if (returnFocus) toggle.focus();
  }
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
      nav.classList.toggle('open', open);
    });
    nav.querySelectorAll('a').forEach(link => link.addEventListener('click', () => closeNav()));
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') closeNav(true);
    });
    document.addEventListener('click', event => {
      if (!event.target.closest('.site-header')) closeNav();
    });
    window.matchMedia('(min-width: 881px)').addEventListener('change', event => {
      if (event.matches) closeNav();
    });
  }

  let noticeTimer;
  function notify(message) {
    const node = document.getElementById('notice');
    if (!node) return;
    clearTimeout(noticeTimer);
    node.textContent = message;
    node.classList.add('show');
    noticeTimer = setTimeout(() => node.classList.remove('show'), 6500);
  }
  document.querySelectorAll('[data-social]').forEach(button => {
    button.addEventListener('click', () => notify(`For our official ${button.dataset.social} link, please email greatvision01@hotmail.com. Social URLs have not been published on this site.`));
  });

  const filters = [...document.querySelectorAll('[data-model-filter]')];
  const cards = [...document.querySelectorAll('[data-categories]')];
  filters.forEach(button => button.addEventListener('click', () => {
    const category = button.dataset.modelFilter;
    filters.forEach(filter => filter.setAttribute('aria-pressed', String(filter === button)));
    let count = 0;
    cards.forEach(card => {
      const show = category === 'all' || card.dataset.categories.split(' ').includes(category);
      card.hidden = !show;
      if (show) count++;
    });
    const status = document.getElementById('filter-status');
    if (status) status.textContent = `${count} model families shown.`;
  }));

  const form = document.getElementById('quote-form');
  if (form) {
    const params = new URLSearchParams(window.location.search);
    const model = params.get('model');
    form.querySelectorAll('[data-model]').forEach(input => {
      if (input.dataset.model === model) input.checked = true;
    });
    const audience = form.querySelector('#audience');
    if ([...audience.options].some(option => option.value === params.get('audience'))) {
      audience.value = params.get('audience');
    }
    form.addEventListener('submit', event => {
      event.preventDefault();
      if (!form.reportValidity()) return;
      const data = new FormData(form);
      const team = audience.options[audience.selectedIndex].text;
      const models = data.getAll('models').join(', ') || 'To be discussed';
      const body = [
        'AI TOKEN & API KEY SUPPLY INQUIRY', '',
        `Name: ${data.get('name')}`, `Work email: ${data.get('email')}`,
        `Company: ${data.get('company')}`, `Team: ${team}`,
        `Model families: ${models}`, `Estimated monthly volume: ${data.get('volume')}`,
        `Target region: ${data.get('region') || 'To be discussed'}`, '',
        'Workload and requirements:', String(data.get('message')), '',
        'Please confirm model variants, key resource allocation, quotas, delivery,',
        'text token rates or video billing units, availability, validity,',
        'replenishment and written commercial terms.'
      ].join('\n');
      const subject = `Great Vision | AI token quote | ${data.get('company')}`;
      const panel = document.getElementById('inquiry-draft');
      document.getElementById('draft-text').value = body;
      document.getElementById('draft-email').href = `mailto:greatvision01@hotmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      panel.hidden = false;
      panel.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
      notify('Your inquiry is prepared—not sent. Open the email draft or copy the text to send it.');
    });
    document.getElementById('copy-inquiry').addEventListener('click', async () => {
      const text = document.getElementById('draft-text');
      try {
        await navigator.clipboard.writeText(text.value);
        notify('Inquiry text copied. Paste it into your email and send it to greatvision01@hotmail.com.');
      } catch {
        text.focus();
        text.select();
        notify('The text is selected. Use your device’s Copy command, then paste it into your email.');
      }
    });
  }
});
