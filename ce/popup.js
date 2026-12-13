// Handle displaying errors
chrome.storage.local.get(["data"], function(result) {
    console.log("YAY!!!")
    var errorList = document.getElementById("error-list");
    result.data.forEach(function(item) {
      var li = document.createElement("li");
      li.textContent = JSON.stringify(item);
      errorList.appendChild(li);
    });
  });  

window.onload = function() {
  chrome.identity.getAuthToken({interactive: true}, function(token) {
    console.log(token);

    // Display the token in the oauthtoken-div
    document.getElementById('oauthtoken-div').innerText = token;

    const url = 'http://127.0.0.1:8001/user';
    const headers = {
        'GOOGLE-OAUTH-TOKEN': token
    };

    fetch(url, {
        method: 'GET',
        headers: headers
    })
    .then(response => {
        if (!response.ok) {
            throw new Error('Network response was not ok');
        }
        return response.json();
    })
    .then(data => {
        console.log(data);
    })
    .catch(error => {
        console.error('There was a problem with your fetch operation:', error);
    });
  });
};

