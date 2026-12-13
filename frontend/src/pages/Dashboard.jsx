
function Dashboard() {
  return (
    <div>
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-slate-800">
          Dashboard
        </h1>

        <p className="mt-2 text-slate-500">
          Welcome to KnowForge AI. Manage and explore your knowledge.
        </p>
      </div>

      {/* Statistics Cards */}
      <div className="grid grid-cols-1 gap-6 md:grid-cols-3">

        <div className="rounded-xl bg-white p-6 shadow-sm">
          <p className="text-sm text-slate-500">Total Knowledge</p>
          <h2 className="mt-2 text-3xl font-bold text-blue-600">
            120
          </h2>
        </div>

        <div className="rounded-xl bg-white p-6 shadow-sm">
          <p className="text-sm text-slate-500">Categories</p>
          <h2 className="mt-2 text-3xl font-bold text-green-600">
            12
          </h2>
        </div>

        <div className="rounded-xl bg-white p-6 shadow-sm">
          <p className="text-sm text-slate-500">Contributors</p>
          <h2 className="mt-2 text-3xl font-bold text-purple-600">
            35
          </h2>
        </div>

      </div>

      {/* Recent Knowledge */}
      <div className="mt-10 rounded-xl bg-white p-6 shadow-sm">
        <h2 className="mb-5 text-xl font-semibold text-slate-800">
          Recently Added Knowledge
        </h2>

        <div className="border-b border-slate-100 py-4">
          <h3 className="font-medium text-slate-700">
            Introduction to Artificial Intelligence
          </h3>
          <p className="mt-1 text-sm text-slate-500">
            Category: AI & Machine Learning
          </p>
        </div>

        <div className="border-b border-slate-100 py-4">
          <h3 className="font-medium text-slate-700">
            Understanding React Hooks
          </h3>
          <p className="mt-1 text-sm text-slate-500">
            Category: Web Development
          </p>
        </div>

        <div className="py-4">
          <h3 className="font-medium text-slate-700">
            Introduction to Cloud Computing
          </h3>
          <p className="mt-1 text-sm text-slate-500">
            Category: Cloud Computing
          </p>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
