import { useState } from "react";

export function Sample({ active }: { active: boolean }) {
	if (active) useState(0);
	return null;
}
