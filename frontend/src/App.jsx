import { useEffect, useState } from "react";
import { getContests } from "./services/api";
import ContestCard from "./components/ContestCard";
import "./App.css";

function App() {
    const [contests, setContests] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");
    const [platform, setPlatform] = useState("");

    useEffect(() => {
        const fetchContests = async () => {
            setLoading(true);
            setError("");

            try {
                const data = await getContests(platform);
                setContests(data);
            } catch (err) {
                setError("Failed to load contests.");
            } finally {
                setLoading(false);
            }
        };

        fetchContests();
    }, [platform]);

    return (
        <div className="app">
            <header className="header">
                <h1>CP Contest Tracker</h1>

                <p>
                    Track upcoming competitive programming contests
                </p>
            </header>

            <div className="filters">
                <button
                    className={platform === "" ? "active" : ""}
                    onClick={() => setPlatform("")}
                >
                    All
                </button>

                <button
                    className={platform === "codeforces" ? "active" : ""}
                    onClick={() => setPlatform("codeforces")}
                >
                    Codeforces
                </button>

                <button
                    className={platform === "leetcode" ? "active" : ""}
                    onClick={() => setPlatform("leetcode")}
                >
                    LeetCode
                </button>

                <button
                    className={platform === "codechef" ? "active" : ""}
                    onClick={() => setPlatform("codechef")}
                >
                    CodeChef
                </button>
            </div>

            {loading && <h2>Loading contests...</h2>}

            {error && <h2>{error}</h2>}

            {!loading && !error && (
                <main className="contest-grid">
                    {contests.length === 0 ? (
                        <p>No upcoming contests found.</p>
                    ) : (
                        contests.map((contest) => (
                            <ContestCard
                                key={contest.id}
                                contest={contest}
                            />
                        ))
                    )}
                </main>
            )}
        </div>
    );
}

export default App;