// Create the button element
const button = document.createElement('button');
button.id = 'silentteacher-button';
button.textContent = 'ST';



// Read text from the page
function readTextFromPage() {
    const rects = document.querySelectorAll('rect[aria-label]');
    let concatenatedText = '';

    rects.forEach(rect => {
        const text = rect.getAttribute('aria-label');
        concatenatedText += text + '\n';
    });

    return concatenatedText;
}

// Add an event listener from background script.
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    console.log('Message received:', request);
    button.classList.remove('clicked');

    if (request.action === 'show-grammatical-errors') {
        // show errors in a popup.
        const grammatical_errors = request.grammatical_errors;
        console.log('Grammatical Errors:', grammatical_errors);
    }

    if (request.grammatical_errors) {
        // Save error data in local storage
        // to display in popup
        chrome.runtime.sendMessage({ action: "saveData", data: request.grammatical_errors });
    }
});



button.addEventListener('click', () => {
    console.log('Button clicked!');

    // start animation on the button
    button.classList.toggle('clicked');

    const contents = readTextFromPage();
    console.log('Contents:', contents);

    // Send a message to the background script
    chrome.runtime.sendMessage({
        action: 'get-grammatical-errors',
        contents: contents
    });
});

if (!document.getElementById('silentteacher-button')) {
   // Append the button to the document body
   document.body.appendChild(button);
}

