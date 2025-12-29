fetch('header.html')
    .then(response => response.text())
    .then(data => {
        document.getElementById('header-container').innerHTML = data;
    })
    .catch(error => 
        console.error("Error fetching header:", error));

fetch('sidebar.html')
    .then(res => res.text())
    .then(data => {
        document.getElementById('sidebar-container').innerHTML = data;
    })
    .catch(error =>
        console.error("Error fetching sidebar:", error));

fetch('footer.html')
    .then(res => res.text())
    .then(data => {
        document.getElementById('footer-container').innerHTML = data;
    })
    .catch(error =>
        console.error("Error fetching footer:", error));

async function loadCategories(){
    const res = await fetch('http://localhost:8000/api/categories')
    const data = await res.json()
    const categoriesGrid = document.querySelector('.category-grid')
    categoriesGrid.innerHTML = data.map(
        cat =>`
            <div class="cat-item">
                <div class="cat-image">
                    <img src="${cat.image_url}"></img>
                </div>
                <div class="cat-name">${cat.name}</div>
            </div>`).join('');
}

async function loadProducts() {
    const res = await fetch('http://localhost:8000/api/products')
    const data = await res.json()
    const productsGrid = document.querySelector('.product-grid')
    productsGrid.innerHTML = data.map(
        prod => `
            <div class="product-card">
                <i class="far fa-heart wishlist-bt"></i>
                <div class="product-img"><img src="${prod.image_url}" alt="${prod.name}"></div>
                <a href="#" class="product-title">${prod.name}</a>
                <div class="rating">
                    <i class="fas fa-star"></i>
                    <i class="fas fa-star"></i>
                    <i class="fas fa-star"></i>
                    <i class="fas fa-star"></i>
                    <i class="fas fa-star"></i>
                    <span>(${prod.rating || 5.0})</span>
                </div>
                <div class="price-row">
                    <div class="price">$${prod.price}</div>
                    ${prod.old_price ? `<div class="old-price">$${prod.old_price}</div>` : ''}
                </div>
                <div class="add-cart-row">
                    <div class="quantity"><span class="quantity-btn">-</span> 1 <span class="quantity-btn">+</span></div>
                    <div class="add-btn">Add to cart</div>
                </div>
            </div>`
    ).join('');
}

document.addEventListener('DOMContentLoaded', () =>{
    loadProducts();
    loadCategories();
})