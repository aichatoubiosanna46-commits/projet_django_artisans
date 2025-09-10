

    // Slider functionality
    const sliderContainer = document.getElementById('sliderContainer');
    const sliderNav = document.getElementById('sliderNav');
    const slides = document.querySelectorAll('.slide');
    let currentSlide = 0;

    // Create navigation dots
    slides.forEach((_, index) => {
      const dot = document.createElement('div');
      dot.classList.add('nav-dot');
      if (index === 0) dot.classList.add('active');
      dot.addEventListener('click', () => goToSlide(index));
      sliderNav.appendChild(dot);
    });

    const navDots = document.querySelectorAll('.nav-dot');

    function goToSlide(index) {
      currentSlide = index;
      sliderContainer.style.transform = `translateX(-${index * 100}%)`;
      
      navDots.forEach((dot, i) => {
        dot.classList.toggle('active', i === index);
      });
    }

    // Auto-slide
    setInterval(() => {
      currentSlide = (currentSlide + 1) % slides.length;
      goToSlide(currentSlide);
    }, 5000);

    // Mobile menu toggle
    function toggleMenu() {
      const navLinks = document.getElementById('nav-links');
      const hamburger = document.getElementById('hamburger-icon');
      const closeIcon = document.getElementById('close-icon');

      navLinks.classList.toggle('active');

      if (navLinks.classList.contains('active')) {
        hamburger.style.display = 'none';
        closeIcon.style.display = 'block';
      } else {
        hamburger.style.display = 'block';
        closeIcon.style.display = 'none';
      }
    }

    // Smooth scrolling for navigation
    document.querySelectorAll('#nav-links li').forEach(item => {
      item.addEventListener('click', function() {
        if (window.innerWidth <= 768) {
          toggleMenu();
        }
      });
    });

    // Header scroll effect
    window.addEventListener('scroll', () => {
      const header = document.querySelector('.main-header');
      if (window.scrollY > 100) {
        header.style.background = 'rgba(255, 255, 255, 0.98)';
        header.style.boxShadow = '0 4px 20px rgba(0, 0, 0, 0.1)';
      } else {
        header.style.background = 'rgba(255, 255, 255, 0.95)';
        header.style.boxShadow = '0 4px 6px -1px rgba(0, 0, 0, 0.1)';
      }
    });

    // Course cards animation on scroll
    const observerOptions = {
      threshold: 0.1,
      rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.style.animation = 'fadeInUp 0.6s ease-out forwards';
        }
      });
    }, observerOptions);

    document.querySelectorAll('.course-card').forEach(card => {
      card.style.opacity = '0';
      observer.observe(card);
    });