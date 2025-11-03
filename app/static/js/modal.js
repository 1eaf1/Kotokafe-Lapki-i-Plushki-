let scrollbarWidth = window.innerWidth - document.body.clientWidth

const show = (state) => {
    document.querySelector(".modal-block.create").style.display = state
    document.querySelector(".modal-filter.create").style.display = state

    if (state == 'flex') {
        document.body.style.overflowY = 'hidden'
        document.body.style.paddingRight = `${scrollbarWidth}px`;
    } else {
        document.body.style.overflowY = ''
        document.body.style.paddingRight = '0px';
    }
}

function closeEntryWindow(state) {
    document.querySelector(".modal-block.edit").style.display = state
    document.querySelector(".modal-filter.edit").style.display = state
    document.body.style.overflowY = ''
    document.body.style.paddingRight = '0px';
}

function showUpdateEntryWindow(state, title, body) {
    document.querySelector(".modal-block.edit").style.display = state
    document.querySelector(".modal-filter.edit").style.display = state
    if (state == 'flex') {
        document.body.style.overflowY = 'hidden'
        document.body.style.paddingRight = `${scrollbarWidth}px`;
    } else {
        document.body.style.overflowY = ''
        document.body.style.paddingRight = '0px';
    }
    ModalTitle = document.querySelector(".modal-title.edit")
    ModalTextArea = document.querySelector(".modal-textarea.edit")
    ModalTitle.value = title.textContent
    ModalTextArea.value = body.textContent    
}

function showEditWindow(state) {
    document.querySelector('.modal-block.edit').style.display = state
    document.querySelector('.modal-filter.edit').style.display = state
    if (state == 'flex') {
        document.body.style.overflowY = 'hidden'
        document.body.style.paddingRight = `${scrollbarWidth}px`;
    } else {
        document.body.style.overflowY = ''
        document.body.style.paddingRight = '0px';
    }
}


