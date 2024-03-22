window.onload = function() {
  document.querySelector('button').addEventListener('click', function() {
    chrome.identity.getAuthToken({interactive: true}, function(token) {
      console.log(token);
      // Display the token in the oauthtoken-div
      document.getElementById('oauthtoken-div').innerText = token;
    });
  });
};