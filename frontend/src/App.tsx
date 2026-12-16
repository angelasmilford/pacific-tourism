import { Link, Route, Routes } from "react-router";

import { AuthProvider, useAuth } from "./AuthContext";
import AssistantPage from "./pages/AssistantPage";
import CountryPage from "./pages/CountryPage";
import DestinationPage from "./pages/DestinationPage";
import HomePage from "./pages/HomePage";
import LoginPage from "./pages/LoginPage";
import RegisterPage from "./pages/RegisterPage";
import TripPage from "./pages/TripPage";

import "./App.css";

function SiteHeader() {
  const { user, isLoading, logout } = useAuth();

  return (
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

        <div className="nav-account">
          {isLoading ? (
            <span>Loading...</span>
          ) : user ? (
            <>
              <Link to="/trip">My trip</Link>
              <span className="nav-user">
                {user.display_name || user.username}
              </span>
              <button
                className="nav-button"
                type="button"
                onClick={() => void logout()}
              >
                Log out
              </button>
            </>
          ) : (
            <>
              <Link to="/login">Log in</Link>
              <Link className="nav-button" to="/register">
                Create account
              </Link>
            </>
          )}
        </div>
      </nav>
    </header>
  );
}

export default function App() {
  return (
    <AuthProvider>
      <SiteHeader />

      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route
          path="/destinations/:id"
          element={<DestinationPage />}
        />
        <Route path="/countries/:slug" element={<CountryPage />} />
        <Route path="/assistant" element={<AssistantPage />} />
        <Route path="/login" element={<LoginPage />} />
        <Route path="/register" element={<RegisterPage />} />
        <Route path="/trip" element={<TripPage />} />
      </Routes>
    </AuthProvider>
  );
}