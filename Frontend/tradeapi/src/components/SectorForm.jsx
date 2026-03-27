import { useState } from "react";
import { analyzeSector } from "../services/api";

const sectors = [
  { value: "technology", label: "Technology" },
  { value: "pharmaceuticals", label: "Pharmaceuticals" },
  { value: "agriculture", label: "Agriculture" },
  { value: "finance", label: "Finance" },
  { value: "energy", label: "Energy" },
];

export default function SectorForm({ onAnalyze, onStart, loading, setLoading }) {
  const [sector, setSector] = useState("technology");

  const handleSubmit = async (event) => {
    event.preventDefault();
    onStart();
    setLoading(true);

    try {
      const data = await analyzeSector(sector);
      onAnalyze({ sector: data.sector, report: data.report, error: "" });
    } catch (error) {
      onAnalyze({ sector, report: "", error: error.message });
    } finally {
      setLoading(false);
    }
  };

  return (
    <form
      onSubmit={handleSubmit}
      className="w-full rounded-2xl border border-slate-200 bg-white p-6 shadow-sm"
    >
      <h2 className="mb-4 text-xl font-semibold text-slate-900">Analyze Market Sector</h2>

      <label htmlFor="sector" className="mb-2 block text-sm font-medium text-slate-700">
        Sector
      </label>
      <select
        id="sector"
        value={sector}
        onChange={(event) => setSector(event.target.value)}
        className="mb-4 w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-slate-900 outline-none transition focus:border-blue-500 focus:ring-2 focus:ring-blue-200"
      >
        {sectors.map((item) => (
          <option key={item.value} value={item.value}>
            {item.label}
          </option>
        ))}
      </select>

      <button
        type="submit"
        disabled={loading}
        className="inline-flex w-full items-center justify-center rounded-lg bg-blue-600 px-4 py-2.5 font-medium text-white transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:bg-blue-400"
      >
        {loading ? "Analyzing..." : "Analyze Sector"}
      </button>
    </form>
  );
}