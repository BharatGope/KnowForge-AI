
import { Link } from "react-router-dom";

function Sidebar() {
  return (
 <aside className="min-h-screen w-56 shrink-0 bg-slate-900 p-4 text-white md:w-64 md:p-5">
     <h2 className="mb-8 hidden text-2xl font-bold md:block">
  KnowForge AI
</h2>

      <nav className="space-y-3">
        <Link
          to="/dashboard"
          className="block rounded-lg bg-slate-800 px-4 py-3 hover:bg-slate-700"
        >
          Dashboard
        </Link>

        <Link
          to="/knowledge"
          className="block rounded-lg px-4 py-3 hover:bg-slate-700"
        >
          Knowledge Library
        </Link>

        <Link
          to="/knowledge/new"
          className="block rounded-lg px-4 py-3 hover:bg-slate-700"
        >
          Submit Knowledge
        </Link>
      </nav>
    </aside>
  );
}

export default Sidebar;
