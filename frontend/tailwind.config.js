import frappeUIPreset from "frappe-ui/tailwind"

// No page here uses a frappe-ui Vue component or a Tailwind utility class —
// every page is styled entirely through nocturne.css's hand-rolled classes
// and inline styles (see frontend/src/nocturne.css). Scanning frappe-ui's
// component sources for content was generating Tailwind utility CSS for
// buttons/dialogs/editors that are never rendered, bloating every page's
// stylesheet for zero visual effect — content is scoped to this app's own
// source only.
export default {
	presets: [frappeUIPreset],
	content: ["./src/**/*.{vue,js,ts,jsx,tsx}"],
	theme: {
		extend: {},
	},
	plugins: [],
}
