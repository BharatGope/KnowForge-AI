import { useState } from "react";
const knowledgeData = [
  {
    id: 1,
    title: "Introduction to Artificial Intelligence",
    category: "AI & Machine Learning",
    description: "Learn the fundamentals of AI and its real-world applications.",
  },
  {
    id: 2,
    title: "Understanding React Hooks",
    category: "Web Development",
    description: "Understand useState, useEffect and other React hooks.",
  },
  {
    id: 3,
    title: "Cloud Computing Fundamentals",
    category: "Cloud Computing",
    description: "Explore cloud services, deployment and infrastructure.",
  },
];

function KnowledgeList() {
  const [searchTerm, setSearchTerm] = useState("");

const filteredKnowledge = knowledgeData.filter((item) =>
  item.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
  item.category.toLowerCase().includes(searchTerm.toLowerCase())
);
  return (
    <div>
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-slate-800">
          Knowledge Library
        </h1>

        <p className="mt-2 text-slate-500">
          Explore and discover shared knowledge.
        </p>
      </div>

      <div className="mb-6">
        <input
        value={searchTerm}
onChange={(e) => setSearchTerm(e.target.value)}
          type="text"
          placeholder="Search knowledge..."
          className="w-full rounded-lg border border-slate-300 bg-white px-4 py-3 outline-none focus:border-blue-500"
        />
      </div>

      <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
       {filteredKnowledge.map((item) => (
          <div
            key={item.id}
            className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm"
          >
            <span className="rounded-full bg-blue-100 px-3 py-1 text-xs font-medium text-blue-700">
              {item.category}
            </span>

            <h2 className="mt-4 text-lg font-semibold text-slate-800">
              {item.title}
            </h2>

            <p className="mt-2 text-sm text-slate-500">
              {item.description}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}

export default KnowledgeList;
