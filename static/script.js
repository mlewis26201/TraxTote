// Fetch items from API
fetch('/api/items')
    .then(response => response.json())
    .then(data => {
        const itemsDiv = document.getElementById('items');
        itemsDiv.innerHTML = '<h2>Items:</h2><ul>' + data.items.map(item => `<li>${JSON.stringify(item)}</li>`).join('') + '</ul>';
    });