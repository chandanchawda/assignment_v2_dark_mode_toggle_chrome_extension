chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.action === 'toggleDarkMode') {
    if (message.enabled) {
      chrome.scripting.insertCSS({
        target: { tabId: message.tabId },
        files: ['dark-mode.css']
      }).catch(err => console.log('Error inserting CSS:', err));
    } else {
      chrome.scripting.removeCSS({
        target: { tabId: message.tabId },
        files: ['dark-mode.css']
      }).catch(err => console.log('Error removing CSS:', err));
    }
  }
});