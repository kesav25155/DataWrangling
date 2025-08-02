// JavaScript for functionality across pages

// Example: Dynamically generate buttons in index.html
document.addEventListener('DOMContentLoaded', function () {
    const buttonContainer = document.getElementById('buttonContainer');
    const buttonCount = 250; // Number of buttons
    for (let i = 1; i <= buttonCount; i++) {
        const button = document.createElement('button');
        button.textContent = `Button ${i}`;
        buttonContainer.appendChild(button);
    }

    // Example: Handle form submission in next.html
    const nextForm = document.getElementById('nextForm');
    if (nextForm) {
        nextForm.addEventListener('submit', function (event) {
            event.preventDefault();
            // Process form submission, update index.html buttons, etc.
        });
    }

    // Add more JavaScript logic as needed
});
