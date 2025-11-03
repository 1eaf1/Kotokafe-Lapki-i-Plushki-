async function deleteUser(id) {
    const response = await fetch(`http://127.0.0.1:5000/users/${id}`,
        {method: 'DELETE', headers: {'Content-Type':'application/json'}}
    )
    return response
}

async function editUser(id, status) {
    const response = await fetch(`http://127.0.0.1:5000/users/${id}`,
        { method: 'PUT', 
          headers: {'Content-Type':'application/json'}, 
          body: JSON.stringify({id: id, status: `${status}`})
        }
    )
    return response
}

const deleteButtons = document.querySelectorAll('.delete-entry')
for (let i=0; i < deleteButtons.length; i++) {
    deleteButtons[i].addEventListener('click', async function() {
        const tr = this.closest('tr')
        const td = tr.querySelector('.id-td')
        const id = td.textContent
        console.log(id)
        const question = confirm('Вы действительно хотите удалить пользователя?')
        if (question === true) {
            const response = await deleteUser(id)
            console.log(response)
            const result = await response.json()
            // console.log(result)
            if (result['result'] === true) {
                this.closest('tr').remove()
            }
        }
    })
}

form = document.querySelector('.modal-form')
form.addEventListener('submit', async (event) => {
    event.preventDeafault
})


const editButtons = document.querySelectorAll('.edit-entry')
for (let i=0; i < editButtons.length; i++) {
    editButtons[i].addEventListener('click', async function() {
        const tr = this.closest('tr')
        const td = tr.querySelector('.id-td')
        const id = td.textContent
        let statusElement = tr.querySelector('.title-body.status p')
        console.log(statusElement.textContent)
        let selectElement = document.querySelector('.select')
        if (statusElement.textContent === 'admin') {
            selectElement.value = 'admin'
        } else {
            selectElement.value = 'user'
        }
        showEditWindow('flex')
        const submitButton = document.querySelector('.button.mocassin.oneline.changeEntry')
        submitButton.onclick = async (event) => {
            event.preventDeafault
            const status = selectElement.value
            await editUser(id, status)
            showEditWindow('none')
        }
    })
}
