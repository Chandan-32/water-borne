document.addEventListener("DOMContentLoaded",()=>{
    
    // here we are adding products
    const products=[
        {id:1,name:"product 1",price: 12.99},
        {id:1,name:"product 1",price: 22.99},
        {id:1,name:"product 1",price: 30.99},
    ];

    const cart=[]
    const productList = document.getElementById("product-list");
    const cartItems = document.getElementById("cart-items");
    const emptyCartMessage = document.getElementById("empty-cart");
    const cartTotalMessage = document.getElementById("cart-total");
    const totalPriceDisplay = document.getElementById("total-price");
    const checkoutBtn = document.getElementById("checkout-btn");



    products.forEach(product=>{
        const productDiv=document.createElement('div');

        // add class in div------>
        productDiv.classList.add('product')

        productDiv.innerHTML=`
        <span>${product.name}: $${product.price.toFixed(2)}</span>
        <button data-id="${product.id}">Add to card</button> 
        ` ; 
        // inject element :innerhtml--->we can add html element into it
        // toFixed() in JavaScript is a Number method used to format a number to a fixed number of decimal places

        productList.appendChild(productDiv);
    });

    productList.addEventListener('click',(e)=>{
        if(e.target.tagName==='BUTTON'){
            const productId=parseInt(e.target.getAttribute('data-id'));
            const product=products.find(p=>p.id=== productId)
            addToCart(product)

        }
        
    });


    function addToCart(product) {
        cart.push(product);
        renderCart();
        
    }

    function renderCart() {
        cartItems.innerHTML=""
        let totalprice=0;

        if (cart.length>0) {
            emptyCartMessage.classList.add('hidden');
            cartTotalMessage.classList.remove('hidden');
            
            cart.forEach((item,index)=>{
                totalprice+=item.price;
                const cartItem=document.createElement('div');

                cartItem.innerHTML=`
                ${item.name} - $${item.price.toFixed(2)}
                `
                cartItems.appendChild(cartItem);
                totalPriceDisplay.textContent=`${totalprice.toFixed(2)}`;
            })
        }else{
            emptyCartMessage.classList.remove('hidden');
            totalPriceDisplay.textContent=`$0.00`
            
        }
    }

    checkoutBtn.addEventListener('click',()=>{
        cart.length=0;
        // alert("checkout successfully.")
        renderCart()
    })
});