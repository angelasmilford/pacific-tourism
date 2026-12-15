import { Link, Route, Routes } from "react-router";

import AssistantPage from "./pages/AssistantPage";
import CountryPage from "./pages/CountryPage";
import DestinationPage from "./pages/DestinationPage";
import HomePage from "./pages/HomePage";

import "./App.css";

function App() {
  return (
    <>
      <header className="site-header">
        <nav className="site-nav" aria-label="Primary navigation">
          <Link className="brand" to="/">
            <span className="brand-mark">✦</span>
            <span>Pacific Tourism</span>
          </Link>

          <div className="site-nav-links">
            <Link to="/countries/fiji">Fiji</Link>
            <Link to="/countries/samoa">Samoa</Link>
            <Link to="/countries/american-samoa">
              American Samoa
            </Link>
          </div>

          <Link className="nav-assistant" to="/assistant">
            Source assistant <span aria-hidden="true">↗</span>
          </Link>
        </nav>
      </header>

      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route
          path="/destinations/:id"
          element={<DestinationPage />}
        />
        <Route path="/countries/:slug" element={<CountryPage />} />
        <Route path="/assistant" element={<AssistantPage />} />
      </Routes>
    </>
  );
}

export default App;