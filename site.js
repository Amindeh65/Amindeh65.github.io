const menu = document.getElementById('menu');
const navigation = document.getElementById('navigation');
menu.addEventListener('click', () => {
  const expanded = menu.getAttribute('aria-expanded') === 'true';
  menu.setAttribute('aria-expanded', String(!expanded));
  navigation.classList.toggle('open', !expanded);
});
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    menu.setAttribute('aria-expanded', 'false');
    navigation.classList.remove('open');
    menu.focus();
  }
});

const search = document.getElementById('search');
const topic = document.getElementById('topic');
const year = document.getElementById('year');
if (search && topic && year) {
  const cards = [...document.querySelectorAll('.publication-list .publication')];
  const groups = [...document.querySelectorAll('.publication-group:not(.book-chapter)')];
  const parameters = new URLSearchParams(window.location.search);
  search.value = parameters.get('q') || '';
  topic.value = parameters.get('topic') || '';
  year.value = parameters.get('year') || '';

  function filterPublications() {
    let published = 0;
    let preprints = 0;
    const terms = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    for (const card of cards) {
      const matches = terms.every((term) => card.dataset.search.includes(term))
        && (!topic.value || topic.value === card.dataset.topic)
        && (!year.value || year.value === card.dataset.year);
      card.hidden = !matches;
      if (matches && card.dataset.status === 'preprint') preprints++;
      if (matches && card.dataset.status === 'published') published++;
    }
    for (const group of groups) {
      group.hidden = ![...group.querySelectorAll('.publication')].some((card) => !card.hidden);
    }
    document.getElementById('count').textContent = `${published} journal ${published === 1 ? 'article' : 'articles'} · ${preprints} ${preprints === 1 ? 'preprint' : 'preprints'}`;
    document.getElementById('empty').hidden = published + preprints > 0;
    document.querySelector('.book-chapter').hidden = Boolean(search.value.trim() || topic.value || year.value);
  }
  search.addEventListener('input', filterPublications);
  topic.addEventListener('change', filterPublications);
  year.addEventListener('change', filterPublications);
  document.getElementById('reset-filters').addEventListener('click', () => {
    search.value = '';
    topic.value = '';
    year.value = '';
    filterPublications();
    search.focus();
  });
  filterPublications();
}

const copy = document.getElementById('copy');
if (copy) copy.addEventListener('click', async () => {
  const status = document.getElementById('copy-status');
  try {
    await navigator.clipboard.writeText('Amin.Dehghani@dartmouth.edu');
    status.textContent = 'Email copied.';
  } catch {
    status.textContent = 'Select the email address above to copy it.';
  }
});

const showcase = document.querySelector('.figure-showcase');
if (showcase) {
  const slides = [...showcase.querySelectorAll('.figure-slide')];
  const selectors = [...showcase.querySelectorAll('.figure-selector')];
  let currentSlide = 0;
  function showFigure(index) {
    currentSlide = (index + slides.length) % slides.length;
    slides.forEach((slide, position) => { slide.hidden = position !== currentSlide; });
    selectors.forEach((selector, position) => {
      selector.setAttribute('aria-pressed', String(position === currentSlide));
    });
    document.getElementById('figure-status').textContent = slides[currentSlide].getAttribute('aria-label');
  }
  selectors.forEach((selector, index) => {
    selector.addEventListener('click', () => showFigure(index));
  });
  document.getElementById('previous-figure').addEventListener('click', () => showFigure(currentSlide - 1));
  document.getElementById('next-figure').addEventListener('click', () => showFigure(currentSlide + 1));
  showcase.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowLeft') { event.preventDefault(); showFigure(currentSlide - 1); }
    if (event.key === 'ArrowRight') { event.preventDefault(); showFigure(currentSlide + 1); }
  });
}
