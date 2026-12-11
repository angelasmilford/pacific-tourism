import { Link, Route, Routes } from "react-router";

import DestinationPage from "./pages/DestinationPage";
import HomePage from "./pages/HomePage";

import "./App.css";

function App() {
  return (
    <>
      <nav className="site-nav">
        <Link to="/">Pacific Compass</Link>
      </nav>

      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route
          path="/destinations/:id"
          element={<DestinationPage />}
        />
      </Routes>
    </>
  );
}

export default App;