document.getElementById('predictionForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const age = document.getElementById('age').value;
    const gender = document.getElementById('gender').value;
    
    // Hide previous results and errors
    document.getElementById('result').classList.add('hidden');
    document.getElementById('error').classList.add('hidden');
    
    // Show loading
    document.getElementById('loading').classList.remove('hidden');
    
    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                age: age,
                gender: gender
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Prediction failed');
        }
        
        // Hide loading
        document.getElementById('loading').classList.add('hidden');
        
        // Display results
        document.getElementById('resultAge').textContent = data.age;
        document.getElementById('resultGender').textContent = data.gender;
        document.getElementById('predictedInterest').textContent = data.interest;
        document.getElementById('confidence').textContent = data.confidence + '%';
        
        document.getElementById('result').classList.remove('hidden');
        
    } catch (error) {
        document.getElementById('loading').classList.add('hidden');
        document.getElementById('error').textContent = 'Error: ' + error.message;
        document.getElementById('error').classList.remove('hidden');
    }
});

// Clear result when form changes
document.getElementById('age').addEventListener('change', () => {
    document.getElementById('result').classList.add('hidden');
    document.getElementById('error').classList.add('hidden');
});

document.getElementById('gender').addEventListener('change', () => {
    document.getElementById('result').classList.add('hidden');
    document.getElementById('error').classList.add('hidden');
});
