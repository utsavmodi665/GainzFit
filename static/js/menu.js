const button = document.querySelector('.menu-button');
const nav = document.getElementById('main-nav');
button.hidden = false;
document.documentElement.classList.add('js');
button.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  button.setAttribute('aria-expanded', open);
});
