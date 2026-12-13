
import { useState } from "react";

function SubmitKnowledge() {
  const [formData, setFormData] = useState({
    title: "",
    description: "",
    category: "",
    tags: "",
  });

  function handleChange(e) {
    const { name, value } = e.target;

    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  }

  function handleSubmit(e) {
    e.preventDefault();

    console.log("Submitted Knowledge:", formData);

    alert("Knowledge submitted successfully!");

    setFormData({
      title: "",
      description: "",
      category: "",
      tags: "",
    });
  }

  return (
    <div className="max-w-3xl">
      <h1 className="text-3xl font-bold text-slate-800">
        Submit Knowledge
      </h1>

      <p className="mt-2 mb-8 text-slate-500">
        Share your knowledge with the community.
      </p>

      <form
        onSubmit={handleSubmit}
        className="space-y-6 rounded-xl bg-white p-8 shadow-sm"
      >
        <div>
          <label className="mb-2 block font-medium text-slate-700">
            Knowledge Title
          </label>

          <input
            type="text"
            name="title"
            value={formData.title}
            onChange={handleChange}
            placeholder="Enter knowledge title"
            required
            className="w-full rounded-lg border border-slate-300 px-4 py-3 outline-none focus:border-blue-500"
          />
        </div>

        <div>
          <label className="mb-2 block font-medium text-slate-700">
            Description
          </label>

          <textarea
            name="description"
            value={formData.description}
            onChange={handleChange}
            placeholder="Describe your knowledge..."
            rows="5"
            required
            className="w-full rounded-lg border border-slate-300 px-4 py-3 outline-none focus:border-blue-500"
          />
        </div>

        <div>
          <label className="mb-2 block font-medium text-slate-700">
            Category
          </label>

          <select
            name="category"
            value={formData.category}
            onChange={handleChange}
            required
            className="w-full rounded-lg border border-slate-300 px-4 py-3"
          >
            <option value="">Select category</option>
            <option value="AI & Machine Learning">AI & Machine Learning</option>
            <option value="Web Development">Web Development</option>
            <option value="Cloud Computing">Cloud Computing</option>
            <option value="Programming">Programming</option>
          </select>
        </div>

        <div>
          <label className="mb-2 block font-medium text-slate-700">
            Tags
          </label>

          <input
            type="text"
            name="tags"
            value={formData.tags}
            onChange={handleChange}
            placeholder="React, AI, JavaScript"
            className="w-full rounded-lg border border-slate-300 px-4 py-3"
          />
        </div>

        <button
          type="submit"
          className="rounded-lg bg-blue-600 px-6 py-3 font-medium text-white hover:bg-blue-700"
        >
          Submit Knowledge
        </button>
      </form>
    </div>
  );
}

export default SubmitKnowledge;
