
const API_BASE_URL =
    'https://czjabn1wj0.execute-api.ap-south-1.amazonaws.com'

export async function analyzeLogs(logs) {
    if (!logs || !logs.trim()) {
        throw new Error('Please enter application logs first.')
    }

    const response = await fetch(`${API_BASE_URL}/analyze`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ logs }),
    })

    if (!response.ok) {
        throw new Error(`Backend request failed: ${response.status}`)
    }

    return await response.json()
}
