// PRANA MORINGA Brand Website & E-Commerce Logic

let cart = [];

document.addEventListener('DOMContentLoaded', () => {
  initCartDrawer();
  initRecipeFilter();
});

// Cart Functions
function initCartDrawer() {
  const cartTrigger = document.getElementById('cartTrigger');
  const cartClose = document.getElementById('cartClose');
  const cartDrawer = document.getElementById('cartDrawer');

  if (cartTrigger) {
    cartTrigger.addEventListener('click', () => {
      cartDrawer.classList.add('open');
    });
  }

  if (cartClose) {
    cartClose.addEventListener('click', () => {
      cartDrawer.classList.remove('open');
    });
  }
}

function addToCart(title, priceINR, priceUSD) {
  const existing = cart.find(item => item.title === title);
  if (existing) {
    existing.qty += 1;
  } else {
    cart.push({ title, priceINR, priceUSD, qty: 1 });
  }
  renderCart();
  
  // Auto open cart
  const cartDrawer = document.getElementById('cartDrawer');
  if (cartDrawer) cartDrawer.classList.add('open');
}

function removeFromCart(title) {
  cart = cart.filter(item => item.title !== title);
  renderCart();
}

function renderCart() {
  const cartContainer = document.getElementById('cartItemsContainer');
  const cartBadge = document.getElementById('cartBadge');
  const cartTotalINR = document.getElementById('cartTotalINR');

  if (!cartContainer) return;

  const totalItems = cart.reduce((sum, item) => sum + item.qty, 0);
  if (cartBadge) cartBadge.innerText = totalItems;

  if (cart.length === 0) {
    cartContainer.innerHTML = `<div style="text-align:center; padding:2rem; color:var(--text-muted);">Your cart is empty</div>`;
    if (cartTotalINR) cartTotalINR.innerText = '₹0';
    return;
  }

  let totalINR = 0;
  cartContainer.innerHTML = cart.map(item => {
    const itemTotal = item.priceINR * item.qty;
    totalINR += itemTotal;
    return `
      <div class="cart-item">
        <div>
          <div style="font-weight:700; color:#FFF; font-size:0.9rem;">${item.title}</div>
          <div style="font-size:0.8rem; color:var(--accent-gold-light);">₹${item.priceINR} x ${item.qty}</div>
        </div>
        <button onclick="removeFromCart('${item.title}')" style="background:none; border:none; color:#EF4444; cursor:pointer; font-size:1.1rem;">✕</button>
      </div>
    `;
  }).join('');

  if (cartTotalINR) cartTotalINR.innerText = `₹${totalINR.toLocaleString()}`;
}

function checkoutSimulate() {
  if (cart.length === 0) {
    alert("Your cart is empty! Add Moringa products or live plants first.");
    return;
  }
  alert("🎉 Thank you for your order request!\nIn production, this integrates with Razorpay, Stripe, Amazon FBA, or UPI payment gateways.");
  cart = [];
  renderCart();
  document.getElementById('cartDrawer').classList.remove('open');
}

// Recipe Filtering
function initRecipeFilter() {
  const btns = document.querySelectorAll('.recipe-filter-btn');
  const recipes = document.querySelectorAll('.recipe-card');

  btns.forEach(btn => {
    btn.addEventListener('click', () => {
      const cat = btn.getAttribute('data-cat');
      
      btns.forEach(b => b.style.opacity = '0.6');
      btn.style.opacity = '1';

      recipes.forEach(recipe => {
        if (cat === 'all' || recipe.getAttribute('data-cat') === cat) {
          recipe.style.display = 'block';
        } else {
          recipe.style.display = 'none';
        }
      });
    });
  });
}

function playVideoModal(title) {
  alert(`▶️ Playing Video: "${title}"\n(In production, opens video modal or YouTube embed)`);
}
