password = document.getElementById('password')
repeatPassword = document.getElementById('repeatPassword')

password.disabled = true
repeatPassword.disabled = true


details = document.querySelector('details')
details.addEventListener('toggle', () => {
    if (details.open) {
        password.disabled = false
        repeatPassword.disabled = false
    } else {
        password.disabled = true
        repeatPassword.disabled = true
    }
})