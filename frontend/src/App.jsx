import { useState } from "react";

function TreeView({ data }) {

  return (
    <ul>
      {
        Object.entries(data).map(([name, value]) => (

          <li key={name}>

            {
              value === null
              ? `📄 ${name}`
              : (
                <>
                  📁 {name}
                  <TreeView data={value} />
                </>
              )
            }

          </li>

        ))
      }
    </ul>
  );
}

function App() {

  const [url, setUrl] = useState("");
  const [files, setFiles] = useState([]);
  const [repoName, setRepoName] = useState("");
  const [techStack, setTechStack] = useState([]);
  const [tree, setTree] = useState({});
  const [importantFiles, setImportantFiles] = useState([]);

  const analyzeRepo = async () => {

    const response = await fetch(
      "http://127.0.0.1:8000/analyze",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          repo_url: url
        })
      }
    );

    const data = await response.json();

    setRepoName(data.repo_name);
    setFiles(data.files);
    setTechStack(data.tech_stack);
    setTree(data.tree);
    setImportantFiles(data.important_files);
  };

  return (
    <div>

      <h1>GitHub Repository Analyzer</h1>

      <input
        type="text"
        value={url}
        onChange={(e)=>setUrl(e.target.value)}
        placeholder="Paste GitHub URL"
      />

      <button onClick={analyzeRepo}>
        Analyze
      </button>

      <h2>{repoName}</h2>

      <p>Total Files: {files.length}</p>

      <h3>Tech Stack</h3>

      <ul>
        {techStack.map((tech,index)=>(
          <li key={index}>{tech}</li>
        ))}
      </ul>

      <h3>Repository Structure</h3>

      <TreeView data={tree} />

      <h3>Important Files</h3>

      <ul>
      {
        importantFiles.map((file,index)=>(
          <li key={index}>
            ⭐ {file}
          </li>
        ))
      }
      </ul>

    </div>
  );
}

export default App;