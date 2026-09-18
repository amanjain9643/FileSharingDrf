function ContestCard({ contest }) {
    const startTime = new Date(contest.start_time);

    return (
        <div className="contest-card">
            <span className="platform">
                {contest.platform}
            </span>

            <h2>{contest.name}</h2>

            <p>
                <strong>Date:</strong>{" "}
                {startTime.toLocaleDateString(undefined, {
                    day: "numeric",
                    month: "short",
                    year: "numeric",
                })}
            </p>

            <p>
                <strong>Time:</strong>{" "}
                {startTime.toLocaleTimeString(undefined, {
                    hour: "numeric",
                    minute: "2-digit",
                })}
            </p>

            <p>
                <strong>Duration:</strong>{" "}
                {Math.floor(contest.duration_seconds / 60)} minutes
            </p>

            <a
                href={contest.url}
                target="_blank"
                rel="noreferrer"
                className="contest-link"
            >
                View Contest →
            </a>
        </div>
    );
}

export default ContestCard;