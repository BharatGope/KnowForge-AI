import { useState } from "react";
import { Link } from "react-router-dom";

function Navbar() {
  const [isMenuOpen, setIsMenuOpen] = useState(false);

  return (
    <nav className="bg-slate-900 px-5 py-4 text-white">
      <div className="flex items-center justify-between">
        <Link to="/dashboard" className="text-xl font-bold">
          KnowForge AI
        </Link>

        <button
          onClick={() => setIsMenuOpen(!isMenuOpen)}
          className="text-2xl md:hidden"
          aria-label="Toggle navigation menu"
          aria-expanded={isMenuOpen}
        >
          ☰
        </button>
      </div>

      {isMenuOpen && (
        <div className="mt-4 flex flex-col gap-3 md:hidden">
          <Link to="/dashboard" onClick={() => setIsMenuOpen(false)}>
            Dashboard
          </Link>

          <Link to="/knowledge" onClick={() => setIsMenuOpen(false)}>
            Knowledge Library
          </Link>

          <Link to="/knowledge/new" onClick={() => setIsMenuOpen(false)}>
            Submit Knowledge
          </Link>

          <Link to="/login" onClick={() => setIsMenuOpen(false)}>
            Login
          </Link>
        </div>
      )}
    </nav>
  );
}

export default Navbar;