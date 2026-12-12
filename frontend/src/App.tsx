import { Link, Route, Routes } from "react-router";

import DestinationPage from "./pages/DestinationPage";
import HomePage from "./pages/HomePage";
import CountryPage from "./pages/CountryPage";

import AssistantPage from "./pages/AssistantPage";

import "./App.css";

function App() {
  return (
    <>
      <nav className="site-nav">
        <Link className="brand" to="/">
          Pacific Tourism
        </Link>

        <div className="country-nav">
          <Link to="/countries/fiji">Fiji</Link>
          <Link to="/countries/samoa">Samoa</Link>
          <Link to="/countries/american-samoa">
            American Samoa
          </Link>
        </div>

        <Link to="/assistant">Source assistant</Link>
      </nav>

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