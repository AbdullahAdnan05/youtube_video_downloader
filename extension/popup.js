// document.getElementById("download").addEventListener("click", async () => {
//   let [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

//   const status = document.getElementById("status");
//   status.textContent = "Downloading...";

//   if (tab && tab.url.includes("youtube.com/watch")) {
//     fetch("http://localhost:5000/download", {
//       method: "POST",
//       headers: { "Content-Type": "application/json" },
//       body: JSON.stringify({ url: tab.url })
//     })
//     .then(res => res.json())
//     .then(data => {
//       status.textContent = "✅ Downloading Finished: " + data.title;
//     })
//     .catch(err => {
//       status.textContent = `${err}❌ Failed to start download`;
//     });
//   } else {
//     status.textContent = "⚠️ Not a YouTube video";
//   }
// });
document.getElementById("download").addEventListener("click", async () => {
  const btn = document.getElementById("download");
  const status = document.getElementById("status");
  let [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

  if (!tab?.url?.includes("youtube.com/watch")) {
    status.textContent = "⚠️ Not a YouTube video";
    return;
  }

  btn.disabled = true;
  status.textContent = "Downloading...";

  try {
    const res = await fetch("http://localhost:5000/download", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url: tab.url }),
    });

    const rawText = await res.text();
    let data = {};
    try {
      data = JSON.parse(rawText);
    } catch {
      data = { detail: rawText };
    }

    if (!res.ok) {
      throw new Error(data.detail || `Server error (${res.status})`);
    }

    status.textContent = "✅ Downloading Finished: " + data.title;
  } catch (err) {
    status.textContent = `❌ Failed: ${err.message}`;
  } finally {
    btn.disabled = false;
  }
});