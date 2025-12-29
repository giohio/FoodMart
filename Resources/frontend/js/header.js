document.addEventListener('DOMContentLoaded', function() {
    setTimeout(function() {
        const cartToggle = document.getElementById('cartToggle');
        const cartDropdown = document.getElementById('cartDropdown');

        function toggleCartDropdown() {
            if (cartDropdown) {
                cartDropdown.classList.toggle('open');
            }
        }

        if (cartToggle) {
            cartToggle.addEventListener('click', toggleCartDropdown);
        }
    }, 100);
});
 