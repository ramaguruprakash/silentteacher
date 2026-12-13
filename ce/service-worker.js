chrome.action.onClicked.addListener(function() {
  chrome.tabs.create({url: 'index.html'});
});

const getGoogleAuthToken = async () => {
  const tokenObj = await chrome.identity.getAuthToken({ interactive: true });
  return tokenObj.token;
}

const getGrammaticalErrors = async (contents) => {

  const token = await getGoogleAuthToken();
  console.log('Token:', token);
  const response = await fetch('http://localhost:8001/grammatical_errors', {
      method: 'POST',
      headers: {
          'Content-Type': 'application/json',
          'GOOGLE-OAUTH-TOKEN': token
      },
      body: JSON.stringify({ data: contents })
  });

  // catch api errors.
  if (!response.ok) {
      throw new Error('Network response was not ok', response.statusText);
  }

  const data = await response.json();

  return data;
}

const getCurrentTab = async () => {
  let queryOptions = { active: true, lastFocusedWindow: true };

  // `tab` will either be a `tabs.Tab` instance or `undefined`.
  let [tab] = await chrome.tabs.query(queryOptions);

  return tab;
};

// Save data to local storage
chrome.runtime.onMessage.addListener(function(message, sender, sendResponse) {
  if (message.action === "saveData") {
    chrome.storage.local.set({ data: message.data }, function() {
      console.log("Data saved to local storage:", message.data);
    });
  }
});

chrome.runtime.onMessage.addListener(async (request) => {
  console.log('Message received:', request);

  if (request.action === 'get-grammatical-errors') {
    console.log('Getting grammatical errors...', request.contents);

    let currentTab = await getCurrentTab();

    try {
      const grammatical_errors = await getGrammaticalErrors(request.contents);
      console.log('Grammatical Errors:', grammatical_errors);
      chrome.tabs.sendMessage(currentTab.id, {
        action: 'show-grammatical-errors',
        grammatical_errors
      });
    } catch (err) {
      console.error('Error:', err);
      // send error to content script.
      chrome.tabs.sendMessage(currentTab.id, {
        action: 'error',
        error: err
      });
    }
  }
});