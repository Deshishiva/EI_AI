import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const uploadFile = async () => {
    if (!file) {
      alert("Please select a PDF");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await axios.post(
        "http://127.0.0.1:8000/upload",
        formData
      );

      alert(`${res.data.filename} uploaded successfully`);
    } catch (err) {
      console.error(err);
      alert("Upload failed");
    }
  };

  const askQuestion = async () => {
    try {
      const res = await axios.get(
        "http://127.0.0.1:8000/ask",
        {
          params: {
            question,
          },
        }
      );

      setAnswer(JSON.stringify(res.data, null, 2));
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div className="container">
      <h1>DESHI IntelliPlant AI</h1>
      <h3>Industrial Knowledge Intelligence Platform</h3>

      <div className="card">
        <h2> Upload Industrial Document</h2>

        <input
          type="file"
          accept=".pdf"
          onChange={(e) =>
            setFile(e.target.files[0])
          }
        />

        <button onClick={uploadFile}>
          Upload PDF
        </button>
      </div>

      <div className="card">
        <h2> Ask Questions</h2>

        <input
          type="text"
          placeholder="Example: maintenance"
          value={question}
          onChange={(e) =>
            setQuestion(e.target.value)
          }
        />

        <button onClick={askQuestion}>
          Search
        </button>
      </div>

      <div className="card">
        <h2> Results</h2>

        <pre>{answer}</pre>
      </div>
    </div>
  );
}

export default App;