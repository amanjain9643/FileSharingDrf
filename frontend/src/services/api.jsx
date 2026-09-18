const API_URL = "http://127.0.0.1:8000/api/contests/";

export const getContests = async (platform = "") => {
    let url = `${API_URL}?upcoming=true`;

    if (platform) {
        url += `&platform=${platform}`;
    }

    const response = await fetch(url);

    if (!response.ok) {
        throw new Error("Failed to fetch contests");
    }

    return response.json();
};