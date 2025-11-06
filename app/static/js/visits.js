async function deleteVisit(id) {
    const response = await fetch(`http://127.0.0.1:5000/visit/${id}`,
        {method: 'DELETE', headers: {'Content-Type':'application/json'}}
    )
    return response
}


const visitButtons = document.querySelectorAll(".delete-entry")
let visitButtonsCount = visitButtons.length
for (let i=0; i < visitButtons.length; i++) {
    visitButtons[i].addEventListener('click', async () => {
        const question = confirm('Вы действительно хотите удалить запись?')
        if (question) {
            const response = await deleteVisit(visitButtons[i].dataset.visitId)
            const result = await response.json()
            if (result['result'] === true) {
                visitButtons[i].closest('tr').remove()
                visitButtonsCount = visitButtonsCount - 1;
                console.log(visitButtonsCount)
                if (visitButtonsCount === 0) {
                    document.querySelector('.edit-table').remove()
                    document.querySelector('.planning-visits').textContent = 'Пока запланированных посещений нет.'
                }
            }
        }
    })
}

const dateInput = document.getElementById('day');
    const today = new Date().toISOString().split('T')[0];
    dateInput.setAttribute('min', today)



messageTimeVisitLimit = document.querySelector('.message-time-visit-limit')
submitButton = document.getElementById('submit')

function calculateLimitOfTime() {
    timeInput = document.getElementById('start_time').value
    hoursInput = document.getElementById('hours').value

    const hoursToAdd = parseFloat(hoursInput) || 0;

    if (!timeInput) {
        // console.log('Пожалуйста, выберите время начала');
        return;
    }

    const [hours, minutes] = timeInput.split(':').map(Number);

    const date = new Date();
    date.setHours(hours, minutes, 0, 0);
    
    const newDate = new Date(date.getTime() + (hoursToAdd * 60 * 60 * 1000));
    
    const newHours = newDate.getHours().toString().padStart(2, '0');
    const newMinutes = newDate.getMinutes().toString().padStart(2, '0');

    if ((newHours >= 21) || (newHours < 9) || (newHours==21 && newMinutes == 0) || (hoursToAdd > 12) || (hours < 9) || (hours>21)) {
        messageTimeVisitLimit.textContent = 'В это время мы закрыты. Выберите другое время или уменьшите количество часов!'
        messageTimeVisitLimit.style.color = 'red'
        submitButton.disabled = true
    } else {
        messageTimeVisitLimit.textContent = 'Запись доступна.'
        messageTimeVisitLimit.style.color = 'green'
        submitButton.disabled = false
    }
}

timeInput = document.getElementById('start_time')
timeInput.addEventListener('input', () => {
    calculateLimitOfTime()
})

hoursInput = document.getElementById('hours')
hoursInput.addEventListener('input', () => {
    calculateLimitOfTime()
})