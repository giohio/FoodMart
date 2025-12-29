document.addEventListener('DOMContentLoaded', function() {
    setTimeout(function() {
        const cartTrigger = document.getElementById('cartTrigger');
        const cartSidebar = document.getElementById('cartSidebar');
        const closeCartBtn = document.getElementById('closeCartBtn');
        const overlay = document.getElementById('overlay');

        function openCart() {
            cartSidebar.classList.add('open');
            overlay.classList.add('active');
            document.body.style.overflow = 'hidden';
        }

        function closeCart() {
            cartSidebar.classList.remove('open');
            overlay.classList.remove('active');
            document.body.style.overflow = 'auto';
        }

        if (cartTrigger) {
            cartTrigger.addEventListener('click', openCart);
        }
        if (closeCartBtn) {
            closeCartBtn.addEventListener('click', closeCart);
        }
        if (overlay) {
            overlay.addEventListener('click', closeCart);
        }
    }, 100);
});