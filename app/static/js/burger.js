menu = document.getElementById('header-menu-list')
console.log(menu)
burgerButton = document.getElementById('burger-btn')
console.log(burgerButton)
burgerButton.addEventListener('click', () => {
    menu.classList.toggle('open')
})