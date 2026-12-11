const printButton = document.querySelector('#print');
if (printButton) {
  printButton.hidden = false;
  printButton.addEventListener('click', () => window.print());
}

const projectLinks = document.querySelectorAll('.project-index a');
function indicateProject() {
  for (const link of projectLinks) {
    if (link.hash === location.hash) {
      link.setAttribute('aria-current', 'location');
    } else {
      link.removeAttribute('aria-current');
    }
  }
}
indicateProject();
window.addEventListener('hashchange', indicateProject);
