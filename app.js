const navbar = document.querySelector('.navbar');
const hero = document.querySelector('.hero');
let lastScroll = 0;
let lockHide = false;

function updateNavbar() {
    const current = window.scrollY;

    const batas = hero.offsetHeight - navbar.offsetHeight;
    navbar.classList.toggle('scrolled', current > batas);

    if (lockHide) {
        lastScroll = current;
        return;
    }

    if (Math.abs(current - lastScroll) < 8) return;

    if (current > lastScroll && current > 100) {
        navbar.classList.add('hide');
    } else {
        navbar.classList.remove('hide');
    }

    lastScroll = current <= 0 ? 0 : current;
}

window.addEventListener('scroll', updateNavbar);
updateNavbar();

document.querySelectorAll('.navbar a[href^="#"]').forEach(link => {
    link.addEventListener('click', () => {
        lockHide = true;
        navbar.classList.remove('hide');
        setTimeout(() => { lockHide = false; }, 900);
    });
});
//=================
// Projects Section
//=================

// Filter kartu project (All / Web Development / Design / Others)
(function () {
    const filters = document.querySelectorAll('.pj-filter');
    const cards = document.querySelectorAll('.pj-card');

    filters.forEach(btn => {
        btn.addEventListener('click', () => {
            filters.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            const f = btn.dataset.filter;
            cards.forEach(card => {
                card.classList.toggle('is-hidden', f !== 'all' && card.dataset.category !== f);
            });
        });
    });
})();

//=================
// Awards Section
//=================
// Kartu dan banner Awards muncul halus saat di-scroll ke layar
(function () {
    const section = document.querySelector('.awards-section');
    if (!section) return;


    section.classList.add('aw-ready');

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('aw-show');
                observer.unobserve(entry.target);   // animasi cukup sekali
            }
        });
    }, { threshold: 0.15 });

    section.querySelectorAll('.aw-reveal').forEach(el => observer.observe(el));
})();