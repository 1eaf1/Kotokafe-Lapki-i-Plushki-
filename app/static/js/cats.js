async function deleteEntry(id) {
        response = await fetch(`http://127.0.0.1:5000/edit_cats/${id}`, {method: "DELETE", headers: {"Content-Type": "application/json"}})
    // result = await response.json()
}

buttons = document.querySelectorAll(".delete-entry")
for (let i=0; i < buttons.length; i++) {
    buttons[i].addEventListener("click", function() {
        tr = this.closest("tr")
        td = tr.querySelector(".id-td")
        // console.log(td.textContent)
        question = confirm("Вы действительно хотите удалить запись?")
        if (question === true) {
            result = deleteEntry(td.textContent)
            this.closest('tr').remove()
        }
    })
}

async function updateEntry(id, title, body, image_name) {
    response = await fetch(`http://127.0.0.1:5000/edit_cats/${id}`, {
        method: "PUT", 
        headers: {"Content-Type": "application/json"}, 
        body: JSON.stringify({id: id, title: `${title}`, body: `${body}`, image_name: `${image_name}`})
    })
    // console.log(id + " " + title + " " + body + " " + image_name)
}

buttons = document.querySelectorAll('.edit-entry')
for (let i=0; i < buttons.length; i++) {
    buttons[i].addEventListener("click", function() {
        tr = this.closest('tr')
        id = tr.querySelector(".id-td")
        title = tr.querySelector('.title-body.title-cat')
        body = tr.querySelector('.title-body.title-description')
        img_tag = tr.querySelector('.edit-image-cell')

        imagePath = img_tag.src
        // console.log(imagePath)

        const prefix = 'http_127.0.0.15000_static_uploads_';
        if (img_tag) {
            let img_src = img_tag.src;
            while (img_src.includes(prefix)) {
                img_src = img_src.replace(prefix, '');
            }
            imagePath = img_src.split('/').pop()
            if (imagePath === 'koshka.jpg') {
                imagePath = 'static\\images\\icons\\' + imagePath
            }
            // console.log(imagePath)
        } 
        

        image = document.querySelector(".modal-file")
        image_name = image.value
        // console.log(image_name)
        // console.log(id.textContent + " " + title.textContent + " " + body.textContent)
        showUpdateEntryWindow('flex', title, body)
        ModalTitle = document.querySelector(".modal-title.edit")
        ModalTextArea = document.querySelector(".modal-textarea.edit")
        ModalFile = document.querySelector('.modal-file')
        ModalFile.value = ''
        // console.log(ModalFile.value)
        submitButton = document.querySelector('.button.mocassin.oneline.changeEntry')
        updateImage = document.querySelector(".upload")
        submitButton.onclick = async (event) => {
            event.preventDefault()
            if (ModalFile.files.length === 0) {
                await updateEntry(id.textContent, ModalTitle.value, ModalTextArea.value, imagePath)
            } else {
                await updateEntry(id.textContent, ModalTitle.value, ModalTextArea.value, ModalFile.value)
            }
            title.textContent = ModalTitle.value
            body.textContent = ModalTextArea.value  
            closeEntryWindow('none')
        }
        // console.log('Файл: ' + img_src)
        updateImage.onclick = async (event) => {
            event.preventDefault()
            uploadFile()
        } 
    })
}

// async function EditImage(id) {
//      response = await fetch(`http://127.0.0.1:5000/edit_cats/${id}`, {
//         method: "POST", 
//         headers: {"Content-Type": "multipart/form-data"}, 
//     })
// }

async function uploadFile() {
    const fileInput = document.getElementById('fileInput');
    const file = fileInput.files[0];
    
    if (!file) {
        return;
    }
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
        const response = await fetch(`http://127.0.0.1:5000/edit_cats/${id}`, {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        console.log('Файл загружен:', result);
    } catch (error) {
        console.error('Ошибка загрузки:', error);
    }
}