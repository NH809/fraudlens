console.log('Smart Phish Detection System Loaded');

// Smooth scrolling

document.querySelectorAll('nav a').forEach(anchor => {

    anchor.addEventListener('click', function(e) {

        e.preventDefault();

        const targetId = this.getAttribute('href');

        const targetSection = document.querySelector(targetId);

        if(targetSection){

            targetSection.scrollIntoView({
                behavior: 'smooth'
            });

        }

    });

});

// URL validation

const form = document.querySelector('form');

if(form){

    form.addEventListener('submit', function(e){

        const input = document.querySelector('input[name="url"]');

        if(input.value.trim() === ''){

            e.preventDefault();

            alert('Please enter a URL');

        }

    });

}