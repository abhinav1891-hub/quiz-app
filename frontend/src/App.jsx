import { useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000/api/generate-quiz/";

function App() {
  const [topic, setTopic] = useState("");
  const [count, setCount] = useState(3);
  const [quiz, setQuiz] = useState(null);
  const [answers, setAnswers] = useState({});
  const [submitted, setSubmitted] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function generateQuiz() {
    setLoading(true);
    setError("");
    setQuiz(null);
    setAnswers({});
    setSubmitted(false);

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic, count: Number(count) }),
      });
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.error || "Something went wrong");
      }
      setQuiz(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  function chooseOption(questionIndex, optionIndex) {
    if (submitted) return;
    setAnswers({ ...answers, [questionIndex]: optionIndex });
  }

  function optionClass(questionIndex, optionIndex, correctIndex) {
    if (submitted) {
      if (optionIndex === correctIndex) return "option correct";
      if (answers[questionIndex] === optionIndex) return "option wrong";
      return "option";
    }
    return answers[questionIndex] === optionIndex ? "option selected" : "option";
  }

  const total = quiz ? quiz.questions.length : 0;
  const answeredCount = Object.keys(answers).length;
  const score = quiz
    ? quiz.questions.filter((q, i) => answers[i] === q.correct_index).length
    : 0;

  return (
    <div className="app">
      <h1>QuizTube</h1>

      <div className="form">
        <input
          type="text"
          placeholder="Enter a topic, e.g. solar system"
          value={topic}
          onChange={(e) => setTopic(e.target.value)}
        />
        <input
          type="number"
          min="1"
          max="10"
          value={count}
          onChange={(e) => setCount(e.target.value)}
        />
        <button onClick={generateQuiz} disabled={loading || !topic.trim()}>
          {loading ? "Generating..." : "Generate Quiz"}
        </button>
      </div>

      {error && <p className="error">{error}</p>}

      {quiz &&
        quiz.questions.map((q, qi) => (
          <div className="question" key={qi}>
            <strong>
              {qi + 1}. {q.question}
            </strong>
            {q.options.map((opt, oi) => (
              <button
                key={oi}
                className={optionClass(qi, oi, q.correct_index)}
                onClick={() => chooseOption(qi, oi)}
              >
                {"ABCD"[oi]}) {opt}
              </button>
            ))}
            {submitted && <p className="explanation">{q.explanation}</p>}
          </div>
        ))}

      {quiz && !submitted && (
        <button onClick={() => setSubmitted(true)} disabled={answeredCount < total}>
          Submit
        </button>
      )}

      {submitted && (
        <p className="score">
          Score: {score} / {total}
        </p>
      )}
    </div>
  );
}

export default App;