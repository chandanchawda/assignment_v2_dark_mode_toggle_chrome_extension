document.addEventListener('DOMContentLoaded', () => {
  const toggle = document.getElementById('mode-toggle');
  const statusText = document.getElementById('status');

  // Load current state from storage
  chrome.storage.local.get('darkModeEnabled', (data) => {
    const isEnabled = data.darkModeEnabled || false;
    toggle.checked = isEnabled;
    statusText.textContent = isEnabled ? 'On' : 'Off';
  });

  toggle.addEventListener('change', () => {
    const enabled = toggle.checked;
    statusText.textContent = enabled ? 'On' : 'Off';
    
    chrome.storage.local.set({ darkModeEnabled: enabled });

    chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
      if (tabs[0]) {
        chrome.runtime.sendMessage({
          action: 'toggleDarkMode',
          enabled: enabled,
          tabId: tabs[0].id
        });
      }
    });
  });
});