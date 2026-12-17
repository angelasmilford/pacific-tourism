import { useState } from "react";
import type { FormEvent } from "react";
import { Link, useNavigate } from "react-router";

import { useAuth } from "../AuthContext";

export default function RegisterPage() {
  const navigate = useNavigate();
  const { register } = useAuth();

  const [form, setForm] = useState({
    username: "",
    email: "",
    display_name: "",
    password: "",
    password_confirm: "",
  });

  const [error, setError] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);

  const [showPassword, setShowPassword] = useState(false);
  const [showPasswordConfirm, setShowPasswordConfirm] =
    useState(false);

  function updateField(
    field: keyof typeof form,
    value: string,
  ) {
    setForm((current) => ({
      ...current,
      [field]: value,
    }));
  }

  async function handleSubmit(
    event: FormEvent<HTMLFormElement>,
  ) {
    event.preventDefault();
    setError("");

    if (
      !form.username.trim() ||
      !form.email.trim() ||
      !form.password ||
      !form.password_confirm
    ) {
      setError("Complete all required fields.");
      return;
    }

    if (form.password !== form.password_confirm) {
      setError("Passwords do not match.");
      return;
    }

    setIsSubmitting(true);

    try {
      await register({
        ...form,
        username: form.username.trim(),
        email: form.email.trim(),
      });

      navigate("/");
    } catch (requestError) {
      setError(
        requestError instanceof Error
          ? requestError.message
          : "Registration failed.",
      );
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <main className="page-shell auth-page">
      <section className="form-card">
        <p className="eyebrow">Plan your Pacific journey</p>
        <h1>Create an account</h1>
        <p>Save destinations and attractions to your personal trip.</p>

        {error && <p className="error">{error}</p>}

        <form className="auth-form" onSubmit={handleSubmit}>
          <label htmlFor="register-username">Username</label>
          <input
            id="register-username"
            value={form.username}
            onChange={(event) =>
              updateField("username", event.target.value)
            }
            autoComplete="username"
            required
          />

          <label htmlFor="register-email">Email</label>
          <input
            id="register-email"
            type="email"
            value={form.email}
            onChange={(event) =>
              updateField("email", event.target.value)
            }
            autoComplete="email"
            required
          />

          <label htmlFor="register-display-name">
            Display name
          </label>
          <input
            id="register-display-name"
            value={form.display_name}
            onChange={(event) =>
              updateField("display_name", event.target.value)
            }
            autoComplete="name"
          />

          <label htmlFor="register-password">Password</label>

          <div className="password-input">
            <input
              id="register-password"
              type={showPassword ? "text" : "password"}
              value={form.password}
              onChange={(event) =>
                updateField("password", event.target.value)
              }
              autoComplete="new-password"
              minLength={8}
              required
            />

            <button
              className="password-toggle"
              type="button"
              onClick={() => setShowPassword((visible) => !visible)}
              aria-label={showPassword ? "Hide password" : "Show password"}
            >
              {showPassword ? "🙈" : "👁"}
            </button>
          </div>

          <label htmlFor="register-password-confirm">
            Confirm password
          </label>

          <div className="password-input">
            <input
              id="register-password-confirm"
              type={showPasswordConfirm ? "text" : "password"}
              value={form.password_confirm}
              onChange={(event) =>
                updateField("password_confirm", event.target.value)
              }
              autoComplete="new-password"
              minLength={8}
              required
            />

            <button
              className="password-toggle"
              type="button"
              onClick={() =>
                setShowPasswordConfirm((visible) => !visible)
              }
              aria-label={
                showPasswordConfirm
                  ? "Hide confirmation password"
                  : "Show confirmation password"
              }
            >
              {showPasswordConfirm ? "🙈" : "👁"}
            </button>
          </div>

          <button type="submit" disabled={isSubmitting}>
            {isSubmitting
              ? "Creating account..."
              : "Create account"}
          </button>
        </form>

        <p>
          Already registered? <Link to="/login">Log in</Link>
        </p>
      </section>
    </main>
  );
}