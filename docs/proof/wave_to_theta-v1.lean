import Std

/-!
# Even-face wave reduction to Theta

Lean companion to wave_to_theta-v6.md.
Check this standalone file with Lean 4.19.0 by running
`lean docs/proof/wave_to_theta-v1.lean` from the repository root.

* The cut counts and deletion criteria implement the proper-cut arguments
  of Lemmas 2 and 4. The minimum-shore argument and the corner parity step
  give the initial merger of Theorem 5.
* The cyclic-order argument of Lemma 6 yields two eligible nonadjacent
  neighbours. Theorem 7 uses these to continue the active wave.
* Theorem 8 is `EvenFaceWave.SuppressionModel.reductionToTheta`. The bound,
  termination of every maximal run, and the three parallel edges of the
  terminal graph are proved separately.

The theorem is relative to a realization of plane cubic multigraphs.
`PlaneLaws` takes the facial incidence facts and the short dual cut/cycle
correspondences as inputs. `Rotation.separate` states the local Jordan
separation property. `SuppressionModel` takes the geometric suppression
relations and the existence and counts from Lemma 3 as inputs.
The formal trace follows the three numbered rules of Theorem 8.
-/

set_option autoImplicit false

/-! ## Edge counts and the smallest two-edge cut -/

namespace EvenFaceWave

/-- Edges are indexed by list position, so parallel edges remain distinct. -/
structure CutGraph where
  order : Nat
  edges : List (Fin order × Fin order)

namespace CutGraph

abbrev Vertex (G : CutGraph) := Fin G.order

abbrev Edge (G : CutGraph) := Fin G.edges.length

abbrev Shore (G : CutGraph) := G.Vertex → Bool

def Proper (G : CutGraph) (S : G.Shore) : Prop :=
  (∃ v, S v = true) ∧ (∃ v, S v = false)

def Crosses (G : CutGraph) (S : G.Shore) (e : G.Edge) : Prop :=
  S (G.edges.get e).1 ≠ S (G.edges.get e).2

def Incident (G : CutGraph) (v : G.Vertex) (e : G.Edge) : Prop :=
  v = (G.edges.get e).1 ∨ v = (G.edges.get e).2

private def edgeCrosses (G : CutGraph) (S : G.Shore) (edge : G.Vertex × G.Vertex) : Bool :=
  S edge.1 != S edge.2

def cutSize (G : CutGraph) (S : G.Shore) : Nat :=
  G.edges.countP (edgeCrosses G S)

def shoreSize (G : CutGraph) (S : G.Shore) : Nat :=
  (List.finRange G.order).countP S

def InTwoCut (G : CutGraph) (e : G.Edge) : Prop :=
  ∃ S : G.Shore, G.Proper S ∧ G.cutSize S = 2 ∧ G.Crosses S e

private def crossesDifferences (G : CutGraph)
    (S T : G.Shore) (edge : G.Vertex × G.Vertex) : Bool :=
  ((S edge.1 && !T edge.1) && (T edge.2 && !S edge.2)) ||
    ((T edge.1 && !S edge.1) && (S edge.2 && !T edge.2))

private def indicator (value : Bool) : Nat :=
  if value then 1 else 0

private theorem uncrossContribution (G : CutGraph) (S T : G.Shore)
    (edge : G.Vertex × G.Vertex) :
    indicator (edgeCrosses G (fun v => S v && T v) edge) +
      indicator (edgeCrosses G (fun v => S v || T v) edge) +
      2 * indicator (crossesDifferences G S T edge) =
      indicator (edgeCrosses G S edge) + indicator (edgeCrosses G T edge) := by
  obtain ⟨u, v⟩ := edge
  simp only [edgeCrosses, crossesDifferences]
  cases S u <;> cases T u <;> cases S v <;> cases T v <;> rfl

private theorem uncrossCounts (G : CutGraph) (S T : G.Shore)
    (edges : List (G.Vertex × G.Vertex)) :
    edges.countP (edgeCrosses G (fun v => S v && T v)) +
      edges.countP (edgeCrosses G (fun v => S v || T v)) +
      2 * edges.countP (crossesDifferences G S T) =
      edges.countP (edgeCrosses G S) + edges.countP (edgeCrosses G T) := by
  induction edges with
  | nil => simp
  | cons edge edges countRest =>
    have countEdge := uncrossContribution G S T edge
    unfold indicator at countEdge
    simp only [List.countP_cons]
    omega

/-- The extra contribution is twice the number of edges between the two shore differences. -/
theorem cutSize_uncrossing (G : CutGraph) (S T : G.Shore) :
    G.cutSize (fun v => S v && T v) + G.cutSize (fun v => S v || T v) ≤
      G.cutSize S + G.cutSize T := by
  have count := uncrossCounts G S T G.edges
  unfold cutSize
  omega

private theorem properCompl (G : CutGraph) {S : G.Shore} (proper : G.Proper S) :
    G.Proper (fun v => !S v) := by
  obtain ⟨⟨inside, hInside⟩, ⟨outside, hOutside⟩⟩ := proper
  exact ⟨⟨outside, by simp [hOutside]⟩, ⟨inside, by simp [hInside]⟩⟩

private theorem cutSize_compl (G : CutGraph) (S : G.Shore) :
    G.cutSize (fun v => !S v) = G.cutSize S := by
  apply List.countP_congr
  intro edge _
  simp [edgeCrosses]

private theorem vertex_mem_finRange {n : Nat} (v : Fin n) : v ∈ List.finRange n := by
  exact List.mem_iff_getElem.mpr ⟨v.val, by simp [v.isLt], by simp⟩

private theorem shoreSize_inter_lt (G : CutGraph) (S T : G.Shore) (v : G.Vertex)
    (inS : S v = true) (outsideT : T v = false) :
    G.shoreSize (fun w => S w && T w) < G.shoreSize S := by
  have partition := List.countP_eq_countP_filter_add (List.finRange G.order) S T
  simp only [List.countP_filter] at partition
  have positive : 0 < (List.finRange G.order).countP (fun w => S w && !T w) :=
    List.countP_pos_iff.mpr ⟨v, vertex_mem_finRange v, by simp [inS, outsideT]⟩
  change (List.finRange G.order).countP (fun w => S w && T w) <
    (List.finRange G.order).countP S
  rw [partition]
  exact Nat.lt_add_of_pos_right positive

private theorem existsMinShore (G : CutGraph)
    (existsTwoCut : ∃ S : G.Shore, G.Proper S ∧ G.cutSize S = 2) :
    ∃ S : G.Shore, G.Proper S ∧ G.cutSize S = 2 ∧
      ∀ T : G.Shore, G.Proper T → G.cutSize T = 2 → G.shoreSize S ≤ G.shoreSize T := by
  classical
  obtain ⟨T, properT, cutT⟩ := existsTwoCut
  suffices ∀ size : Nat,
      (∃ S : G.Shore, G.Proper S ∧ G.cutSize S = 2 ∧ G.shoreSize S = size) →
      ∃ S : G.Shore, G.Proper S ∧ G.cutSize S = 2 ∧
        ∀ T : G.Shore, G.Proper T → G.cutSize T = 2 → G.shoreSize S ≤ G.shoreSize T by
    exact this (G.shoreSize T) ⟨T, properT, cutT, rfl⟩
  intro size
  induction size using Nat.strongRecOn with
  | ind size smallerHasMin =>
    rintro ⟨S, properS, cutS, sizeS⟩
    by_cases smaller : ∃ R : G.Shore, G.Proper R ∧ G.cutSize R = 2 ∧ G.shoreSize R < size
    · obtain ⟨R, properR, cutR, sizeR⟩ := smaller
      exact smallerHasMin (G.shoreSize R) sizeR ⟨R, properR, cutR, rfl⟩
    · refine ⟨S, properS, cutS, ?_⟩
      intro R properR cutR
      apply Nat.le_of_not_gt
      intro sizeR
      exact smaller ⟨R, properR, cutR, sizeS ▸ sizeR⟩

private theorem minShore_internal_edge (G : CutGraph)
    (cutLower : ∀ S : G.Shore, G.Proper S → 2 ≤ G.cutSize S)
    (S : G.Shore) (properS : G.Proper S) (cutS : G.cutSize S = 2)
    (minimal : ∀ T : G.Shore, G.Proper T → G.cutSize T = 2 → G.shoreSize S ≤ G.shoreSize T)
    (e : G.Edge) (leftInS : S (G.edges.get e).1 = true)
    (rightInS : S (G.edges.get e).2 = true) :
    ¬ G.InTwoCut e := by
  rintro ⟨R, properR, cutR, crossesR⟩
  obtain ⟨outside, outsideS⟩ := properS.2
  obtain ⟨T, properT, cutT, crossesT, outsideT⟩ :
      ∃ T : G.Shore, G.Proper T ∧ G.cutSize T = 2 ∧ G.Crosses T e ∧ T outside = false := by
    cases h : R outside with
    | false => exact ⟨R, properR, cutR, crossesR, h⟩
    | true =>
      refine ⟨fun v => !R v, properCompl G properR, (cutSize_compl G R).trans cutR,
        ?_, by simp [h]⟩
      simpa [Crosses] using crossesR
  let ends := G.edges.get e
  change T ends.1 ≠ T ends.2 at crossesT
  obtain ⟨u, v, uInS, uInT, vInS, vOutsideT⟩ :
      ∃ u v, S u = true ∧ T u = true ∧ S v = true ∧ T v = false := by
    cases left : T ends.1 <;> cases right : T ends.2
    · exact (crossesT (left.trans right.symm)).elim
    · exact ⟨ends.2, ends.1, rightInS, right, leftInS, left⟩
    · exact ⟨ends.1, ends.2, leftInS, left, rightInS, right⟩
    · exact (crossesT (left.trans right.symm)).elim
  let inter : G.Shore := fun w => S w && T w
  let union : G.Shore := fun w => S w || T w
  have properInter : G.Proper inter :=
    ⟨⟨u, by simp [inter, uInS, uInT]⟩, ⟨outside, by simp [inter, outsideS]⟩⟩
  have properUnion : G.Proper union :=
    ⟨⟨u, by simp [union, uInS]⟩, ⟨outside, by simp [union, outsideS, outsideT]⟩⟩
  have count : G.cutSize inter + G.cutSize union ≤ G.cutSize S + G.cutSize T :=
    G.cutSize_uncrossing S T
  have interLower := cutLower inter properInter
  have unionLower := cutLower union properUnion
  have cutInter : G.cutSize inter = 2 := by omega
  have smaller : G.shoreSize inter < G.shoreSize S := shoreSize_inter_lt G S T v vInS vOutsideT
  exact (Nat.not_lt_of_ge (minimal inter properInter cutInter)) smaller

private theorem nodup_finRange (n : Nat) : (List.finRange n).Nodup := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.finRange_succ, List.nodup_cons]
    constructor
    · intro mem
      obtain ⟨i, _, eq⟩ := List.mem_map.mp mem
      have impossible := congrArg Fin.val eq
      simp at impossible
    · rw [List.Nodup, List.pairwise_map]
      exact ih.imp (fun ne eq => ne (Fin.succ_inj.mp eq))

private theorem nodup_length_le_of_subset {α : Type} [BEq α] [LawfulBEq α]
    {xs ys : List α} (distinct : xs.Nodup) (subset : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨xNotInRest, restDistinct⟩ := List.nodup_cons.mp distinct
    have xInYs : x ∈ ys := subset (List.mem_cons_self ..)
    have restSubset : xs ⊆ ys.erase x := by
      intro y yInRest
      have ne : y ≠ x := fun eq => xNotInRest (eq ▸ yInRest)
      exact (List.mem_erase_of_ne ne).mpr (subset (List.mem_cons_of_mem _ yInRest))
    have restBound := ih restDistinct restSubset
    simp only [List.length_erase_of_mem xInYs] at restBound
    have positive : 0 < ys.length := List.length_pos_of_mem xInYs
    simp only [List.length_cons]
    omega

private theorem existsVertexAwayFromBoundary (G : CutGraph) (S : G.Shore)
    (larger : G.cutSize S < G.shoreSize S) :
    ∃ v : G.Vertex, S v = true ∧ ∀ e : G.Edge, G.Incident v e → ¬ G.Crosses S e := by
  classical
  let shore := (List.finRange G.order).filter S
  let boundaryEnds := (G.edges.filter (edgeCrosses G S)).map
    (fun edge => if S edge.1 then edge.1 else edge.2)
  have noSubset : ¬ shore ⊆ boundaryEnds := by
    intro subset
    have distinct : shore.Nodup := (nodup_finRange G.order).filter S
    have bound := nodup_length_le_of_subset distinct subset
    change ((List.finRange G.order).filter S).length ≤
      ((G.edges.filter (edgeCrosses G S)).map
        (fun edge => if S edge.1 then edge.1 else edge.2)).length at bound
    rw [List.length_map, ← List.countP_eq_length_filter, ← List.countP_eq_length_filter] at bound
    exact (Nat.not_lt_of_ge bound) larger
  obtain ⟨v, inShore, outsideBoundary⟩ : ∃ v, v ∈ shore ∧ v ∉ boundaryEnds := by
    apply Classical.byContradiction
    intro h
    apply noSubset
    intro v hv
    exact Classical.byContradiction (fun missing => h ⟨v, hv, missing⟩)
  have inS := (List.mem_filter.mp inShore).2
  refine ⟨v, inS, ?_⟩
  intro e incident crosses
  apply outsideBoundary
  apply List.mem_map.mpr
  refine ⟨G.edges.get e, List.mem_filter.mpr ⟨List.get_mem G.edges e, ?_⟩, ?_⟩
  · exact bne_iff_ne.mpr crosses
  · change (if S (G.edges.get e).1 then (G.edges.get e).1 else (G.edges.get e).2) = v
    rcases incident with rfl | rfl
    · exact if_pos inS
    · have outsideS : S (G.edges.get e).1 = false := by
        cases hh : S (G.edges.get e).1
        · rfl
        · exact (crosses (hh.trans inS.symm)).elim
      exact if_neg (fun inS => Bool.false_ne_true (outsideS.symm.trans inS))

/-- A smallest two-edge-cut shore contains a vertex incident only to edges outside all two-cuts. -/
theorem existsVertexAvoidingTwoCuts (G : CutGraph) (nonempty : 0 < G.order)
    (cutLower : ∀ S : G.Shore, G.Proper S → 2 ≤ G.cutSize S)
    (shoreLower : ∀ S : G.Shore, G.Proper S → G.cutSize S = 2 → 4 ≤ G.shoreSize S) :
    ∃ v : G.Vertex, ∀ e : G.Edge, G.Incident v e → ¬ G.InTwoCut e := by
  classical
  by_cases existsTwoCut : ∃ S : G.Shore, G.Proper S ∧ G.cutSize S = 2
  · obtain ⟨S, properS, cutS, minimal⟩ := existsMinShore G existsTwoCut
    have sizeS := shoreLower S properS cutS
    obtain ⟨v, inS, away⟩ := existsVertexAwayFromBoundary G S (by omega)
    refine ⟨v, ?_⟩
    intro e incident
    have same : S (G.edges.get e).1 = S (G.edges.get e).2 :=
      Classical.byContradiction (away e incident)
    apply minShore_internal_edge G cutLower S properS cutS minimal e
    · rcases incident with h | h
      · exact h ▸ inS
      · exact same.trans (h ▸ inS)
    · rcases incident with h | h
      · exact same.symm.trans (h ▸ inS)
      · exact h ▸ inS
  · refine ⟨⟨0, nonempty⟩, ?_⟩
    rintro e _ ⟨S, properS, cutS, _⟩
    exact existsTwoCut ⟨S, properS, cutS⟩

/-- Count both endpoints of each edge, including both occurrences in a loop. -/
def degree (G : CutGraph) (v : G.Vertex) : Nat :=
  (G.edges.flatMap (fun edge => [edge.1, edge.2])).count v

def Cubic (G : CutGraph) : Prop :=
  ∀ v : G.Vertex, G.degree v = 3

/-- An undirected simple graph has neither loops nor parallel edges. -/
def Simple (G : CutGraph) : Prop :=
  (∀ edge ∈ G.edges, edge.1 ≠ edge.2) ∧
    G.edges.Pairwise (fun a b => a ≠ b ∧ a ≠ (b.2, b.1))

private def edgeInside (G : CutGraph) (S : G.Shore) (edge : G.Vertex × G.Vertex) : Bool :=
  S edge.1 && S edge.2

def internalSize (G : CutGraph) (S : G.Shore) : Nat :=
  G.edges.countP (edgeInside G S)

private theorem sum_map_nat_add {α : Type} (xs : List α) (f g : α → Nat) :
    (xs.map (fun x => f x + g x)).sum = (xs.map f).sum + (xs.map g).sum := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    omega

private theorem sum_eq_membership {α : Type} [DecidableEq α] {xs : List α}
    (distinct : xs.Nodup) (a : α) :
    (xs.map (fun x => if a = x then 1 else 0)).sum = if a ∈ xs then 1 else 0 := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨absent, distinctRest⟩ := List.nodup_cons.mp distinct
    rw [List.map_cons, List.sum_cons, ih distinctRest]
    by_cases same : a = x
    · subst x
      simp [absent]
    · simp [same]

private theorem countP_by_vertices {α : Type} [DecidableEq α] (vertices points : List α)
    (S : α → Bool) (distinct : vertices.Nodup)
    (memVertices : ∀ v, v ∈ vertices ↔ S v = true) :
    points.countP S = (vertices.map (fun v => points.count v)).sum := by
  induction points with
  | nil => simp [List.map_const']
  | cons p points ih =>
    simp only [List.count_cons, beq_iff_eq]
    rw [sum_map_nat_add, ← ih, sum_eq_membership distinct p]
    simp only [memVertices p, List.countP_cons]

private theorem count_endpoints (G : CutGraph) (S : G.Shore)
    (edges : List (G.Vertex × G.Vertex)) :
    (edges.flatMap (fun edge => [edge.1, edge.2])).countP S =
      2 * edges.countP (edgeInside G S) + edges.countP (edgeCrosses G S) := by
  induction edges with
  | nil => simp
  | cons edge edges ih =>
    obtain ⟨u, v⟩ := edge
    have pair : indicator (S u) + indicator (S v) =
        2 * indicator (S u && S v) + indicator (S u != S v) := by
      cases S u <;> cases S v <;> rfl
    unfold indicator at pair
    rw [List.flatMap_cons, List.countP_append, ih]
    simp only [List.countP_cons, List.countP_nil, edgeInside, edgeCrosses]
    omega

/-- Count a cubic shore's degree sum through its internal and crossing edges. -/
theorem cubic_shore_degree_count (G : CutGraph) (cubic : G.Cubic) (S : G.Shore) :
    3 * G.shoreSize S = 2 * G.internalSize S + G.cutSize S := by
  let vertices := (List.finRange G.order).filter S
  let endpoints := G.edges.flatMap (fun edge => [edge.1, edge.2])
  have memVertices (v : G.Vertex) : v ∈ vertices ↔ S v = true := by
    simp [vertices, vertex_mem_finRange]
  have count := countP_by_vertices vertices endpoints S
    ((nodup_finRange G.order).filter S) memVertices
  have degrees : (vertices.map (fun v => endpoints.count v)).sum = 3 * G.shoreSize S := by
    have mapped : vertices.map (fun v => endpoints.count v) = vertices.map (fun _ => 3) :=
      List.map_congr_left (fun v _ => cubic v)
    rw [mapped, List.map_const', List.sum_replicate_nat, Nat.mul_comm]
    unfold shoreSize
    rw [List.countP_eq_length_filter]
  exact (count.trans degrees).symm.trans (count_endpoints G S G.edges)

theorem handshake (G : CutGraph) (cubic : G.Cubic) : 3 * G.order = 2 * G.edges.length := by
  have allInside : edgeInside G (fun _ => true) = (fun _ => true) := rfl
  have noneCross : edgeCrosses G (fun _ => true) = (fun _ => false) := rfl
  simpa [shoreSize, cutSize, internalSize, allInside, noneCross] using
    G.cubic_shore_degree_count cubic (fun _ => true)

private theorem length_eq_two {α : Type} {xs : List α} (size : xs.length = 2) :
    ∃ a b, xs = [a, b] := by
  cases xs with
  | nil => simp at size
  | cons a rest =>
    obtain ⟨b, rfl⟩ := List.length_eq_one_iff.mp (Nat.succ.inj size)
    exact ⟨a, b, rfl⟩

/-- In a simple cubic graph, every nonempty proper two-edge-cut shore has at least four vertices. -/
theorem shoreSize_ge_four (G : CutGraph) (cubic : G.Cubic) (simple : G.Simple)
    (S : G.Shore) (proper : G.Proper S) (cut : G.cutSize S = 2) :
    4 ≤ G.shoreSize S := by
  apply Nat.le_of_not_gt
  intro small
  have degrees := G.cubic_shore_degree_count cubic S
  obtain ⟨inside, inS⟩ := proper.1
  have nonempty : 0 < G.shoreSize S :=
    List.countP_pos_iff.mpr ⟨inside, vertex_mem_finRange inside, inS⟩
  have twoVertices : G.shoreSize S = 2 := by omega
  have twoEdges : G.internalSize S = 2 := by omega
  let vertices := (List.finRange G.order).filter S
  let internal := G.edges.filter (edgeInside G S)
  have sizeVertices : vertices.length = 2 :=
    (List.countP_eq_length_filter.symm).trans twoVertices
  have sizeEdges : internal.length = 2 :=
    (List.countP_eq_length_filter.symm).trans twoEdges
  obtain ⟨u, v, verticesEq⟩ := length_eq_two sizeVertices
  obtain ⟨a, b, edgesEq⟩ := length_eq_two sizeEdges
  have memShore (w : G.Vertex) (inShore : S w = true) : w = u ∨ w = v := by
    have mem : w ∈ vertices := List.mem_filter.mpr ⟨vertex_mem_finRange w, inShore⟩
    simpa [verticesEq] using mem
  have endpointCases (e : G.Vertex × G.Vertex) (he : e ∈ internal) :
      e = (u, v) ∨ e = (v, u) := by
    obtain ⟨edgeMem, endsInS⟩ := List.mem_filter.mp he
    have ⟨leftInS, rightInS⟩ := Bool.and_eq_true_iff.mp endsInS
    have loopless := simple.1 e edgeMem
    rcases memShore e.1 leftInS with left | left <;> rcases memShore e.2 rightInS with right | right
    · exact (loopless (left.trans right.symm)).elim
    · exact Or.inl (Prod.ext left right)
    · exact Or.inr (Prod.ext left right)
    · exact (loopless (left.trans right.symm)).elim
  have pairwise : internal.Pairwise (fun e f => e ≠ f ∧ e ≠ f.swap) :=
    simple.2.filter (edgeInside G S)
  rw [edgesEq] at pairwise
  have separate := List.rel_of_pairwise_cons pairwise (List.mem_singleton_self b)
  rcases endpointCases a (by simp [edgesEq]) with aUV | aVU <;>
    rcases endpointCases b (by simp [edgesEq]) with bUV | bVU
  · exact separate.1 (aUV.trans bUV.symm)
  · exact separate.2 (aUV.trans (congrArg Prod.swap bVU).symm)
  · exact separate.2 (aVU.trans (congrArg Prod.swap bUV).symm)
  · exact separate.1 (aVU.trans bVU.symm)

end CutGraph
end EvenFaceWave

/-! ## Counting surviving cut edges -/

namespace EvenFaceWave.CutGraph

/-- Count surviving edges by index so deletions distinguish parallel edges. -/
def cutSizeAfter (G : CutGraph) (S : G.Shore) (deleted : List G.Edge) : Nat :=
  (List.finRange G.edges.length).countP
    (fun e => edgeCrosses G S (G.edges.get e) && !deleted.contains e)

private theorem countP_exclude {α : Type} [BEq α] [LawfulBEq α] (p : α → Bool)
    (xs : List α) (e : α) (nd : xs.Nodup) (mem : e ∈ xs) :
    xs.countP p = xs.countP (fun f => p f && (f != e)) + (if p e then 1 else 0) := by
  induction xs with
  | nil => simp at mem
  | cons a xs ih =>
    obtain ⟨na, hx⟩ := List.nodup_cons.mp nd
    by_cases h : a = e
    · subst a
      have unchanged : xs.countP (fun f => p f && (f != e)) = xs.countP p := by
        apply List.countP_congr
        intro f hf
        have hne : f ≠ e := fun he => na (he ▸ hf)
        simp [hne]
      simp [List.countP_cons, unchanged]
    · have hmem : e ∈ xs := (List.mem_cons.mp mem).resolve_left (Ne.symm h)
      have hh := ih hx hmem
      have htest : (a != e) = true := bne_iff_ne.mpr h
      simp only [List.countP_cons, htest, Bool.and_true]
      omega

private theorem countP_exclude_list {α : Type} [BEq α] [LawfulBEq α] (p : α → Bool)
    (xs removed : List α) (nd : xs.Nodup) (ndr : removed.Nodup) (sub : removed ⊆ xs) :
    xs.countP p =
      xs.countP (fun f => p f && !removed.contains f) + removed.countP p := by
  induction removed generalizing xs with
  | nil => simp
  | cons e rest ih =>
    obtain ⟨notmem, restNodup⟩ := List.nodup_cons.mp ndr
    let xse := xs.filter (fun f => f != e)
    have hfirst := countP_exclude p xs e nd (sub (List.mem_cons_self ..))
    rw [← List.countP_filter] at hfirst
    have hsub : rest ⊆ xse := by
      intro f hf
      have hne : f ≠ e := fun he => notmem (he ▸ hf)
      exact List.mem_filter.mpr ⟨sub (List.mem_cons_of_mem _ hf), bne_iff_ne.mpr hne⟩
    have hh := ih xse (nd.filter _) restNodup hsub
    have hpred : xse.countP (fun f => p f && !rest.contains f) =
        xs.countP (fun f => p f && !(e :: rest).contains f) := by
      unfold xse
      rw [List.countP_filter]
      apply List.countP_congr
      intro f _
      simp [List.contains_cons, Bool.not_or, Bool.and_assoc, Bool.and_comm, Bool.and_left_comm]
    unfold xse at hh
    change xse.countP p = _ at hh
    rw [hpred] at hh
    change xs.countP p = xse.countP p + _ at hfirst
    simp only [List.countP_cons]
    omega

private theorem indexed_edges (G : CutGraph) :
    (List.finRange G.edges.length).map G.edges.get = G.edges := by
  apply List.ext_getElem (by simp)
  intro i hi hj
  rw [List.getElem_map, List.getElem_finRange]
  rfl

theorem cutSizeAfter_add_removed (G : CutGraph) (S : G.Shore)
    (deleted : List G.Edge) (nd : deleted.Nodup) :
    G.cutSizeAfter S deleted + deleted.countP (fun e => edgeCrosses G S (G.edges.get e)) =
      G.cutSize S := by
  have hh := countP_exclude_list (fun e => edgeCrosses G S (G.edges.get e))
    (List.finRange G.edges.length) deleted (nodup_finRange _) nd
    (fun e _ => vertex_mem_finRange e)
  calc
    _ = (List.finRange G.edges.length).countP (fun e => edgeCrosses G S (G.edges.get e)) :=
      hh.symm
    _ = G.cutSize S := by
      simpa only [List.countP_map, Function.comp_def] using
        congrArg (List.countP (edgeCrosses G S)) (indexed_edges G)

end EvenFaceWave.CutGraph

/-! ## Connectivity after deletion -/

namespace EvenFaceWave.CutGraph

inductive Reachable (G : CutGraph) (deleted : List G.Edge) (u : G.Vertex) :
    G.Vertex → Prop
  | refl : Reachable G deleted u u
  | across {v w : G.Vertex} {e : G.Edge} :
      Reachable G deleted u v → e ∉ deleted → G.Incident v e → G.Incident w e →
      Reachable G deleted u w

def ConnectedAfter (G : CutGraph) (deleted : List G.Edge) : Prop :=
  ∀ u v : G.Vertex, Reachable G deleted u v

def ConnectedBridgelessAfter (G : CutGraph) (deleted : List G.Edge) : Prop :=
  G.ConnectedAfter deleted ∧ ∀ e : G.Edge, e ∉ deleted → G.ConnectedAfter (e :: deleted)

theorem cutSizeAfter_pos_iff (G : CutGraph) (S : G.Shore) (deleted : List G.Edge) :
    0 < G.cutSizeAfter S deleted ↔ ∃ e : G.Edge, e ∉ deleted ∧ G.Crosses S e := by
  rw [cutSizeAfter, List.countP_pos_iff]
  constructor
  · rintro ⟨e, _, h⟩
    obtain ⟨hc, hn⟩ := Bool.and_eq_true_iff.mp h
    exact ⟨e, fun hm => by
      rw [Bool.not_eq_true', Bool.eq_false_iff] at hn
      exact hn (List.contains_iff_mem.mpr hm), bne_iff_ne.mp hc⟩
  · rintro ⟨e, hn, hc⟩
    refine ⟨e, vertex_mem_finRange e, Bool.and_eq_true_iff.mpr ⟨bne_iff_ne.mpr hc, ?_⟩⟩
    cases h : deleted.contains e
    · rfl
    · exact (hn (List.contains_iff_mem.mp h)).elim

theorem connectedAfter_iff_cuts (G : CutGraph) (deleted : List G.Edge) :
    G.ConnectedAfter deleted ↔ ∀ S : G.Shore, G.Proper S → 0 < G.cutSizeAfter S deleted := by
  classical
  constructor
  · intro connected S ⟨⟨u, hu⟩, ⟨v, hv⟩⟩
    rw [G.cutSizeAfter_pos_iff]
    apply Classical.byContradiction
    intro noCrossing
    have stays : ∀ {w}, Reachable G deleted u w → S u = S w := by
      intro w path
      induction path with
      | refl => rfl
      | @across _ _ e _ he h₁ h₂ ih =>
        have hno : ¬ G.Crosses S e := fun hc => noCrossing ⟨e, he, hc⟩
        have same : S (G.edges.get e).1 = S (G.edges.get e).2 :=
          Classical.byContradiction hno
        apply ih.trans
        rcases h₁ with rfl | rfl <;> rcases h₂ with rfl | rfl
        · rfl
        · exact same
        · exact same.symm
        · rfl
    have impossible := hu.symm.trans ((stays (connected u v)).trans hv)
    simp at impossible
  · intro cutPositive u v
    apply Classical.byContradiction
    intro unreachable
    let S : G.Shore := fun w => decide (Reachable G deleted u w)
    have proper : G.Proper S :=
      ⟨⟨u, by simp [S, Reachable.refl]⟩, ⟨v, by simp [S, unreachable]⟩⟩
    obtain ⟨e, he, hc⟩ := (G.cutSizeAfter_pos_iff S deleted).mp (cutPositive S proper)
    have same : Reachable G deleted u (G.edges.get e).1 ↔
        Reachable G deleted u (G.edges.get e).2 := by
      constructor <;> intro reach
      · exact .across reach he (Or.inl rfl) (Or.inr rfl)
      · exact .across reach he (Or.inr rfl) (Or.inl rfl)
    exact hc (by simp only [S, same])

private theorem removal_update (G : CutGraph) (S : G.Shore) {deleted : List G.Edge}
    (nd : deleted.Nodup) {e : G.Edge} (he : e ∉ deleted) :
    G.cutSizeAfter S (e :: deleted) + (if edgeCrosses G S (G.edges.get e) then 1 else 0) =
      G.cutSizeAfter S deleted := by
  classical
  have before := G.cutSizeAfter_add_removed S deleted nd
  have after := G.cutSizeAfter_add_removed S (e :: deleted) (List.nodup_cons.mpr ⟨he, nd⟩)
  simp only [List.countP_cons] at after
  omega

/-- The proper-cut characterization of connected bridgeless deletion in Lemma 2. -/
theorem connectedBridgelessAfter_iff_cuts (G : CutGraph) {deleted : List G.Edge}
    (nd : deleted.Nodup) :
    G.ConnectedBridgelessAfter deleted ↔
      ∀ S : G.Shore, G.Proper S → 2 ≤ G.cutSizeAfter S deleted := by
  classical
  constructor
  · rintro ⟨connected, staysConnected⟩ S proper
    have positive := (G.connectedAfter_iff_cuts deleted).mp connected S proper
    obtain ⟨e, he, hc⟩ := (G.cutSizeAfter_pos_iff S deleted).mp positive
    have nowPositive := (G.connectedAfter_iff_cuts (e :: deleted)).mp
      (staysConnected e he) S proper
    have size := G.removal_update S nd he
    have crossed : edgeCrosses G S (G.edges.get e) = true := bne_iff_ne.mpr hc
    simp only [crossed, if_true] at size
    omega
  · intro lower
    refine ⟨(G.connectedAfter_iff_cuts deleted).mpr ?_, fun e he =>
      (G.connectedAfter_iff_cuts (e :: deleted)).mpr ?_⟩
    · intro S hp
      have := lower S hp
      omega
    · intro S hp
      have := lower S hp
      have h := G.removal_update S nd he
      split at h <;> omega

end EvenFaceWave.CutGraph

/-! ## Cyclic order in the plane dual -/

namespace EvenFaceWave

/-- Number of steps in the chosen cyclic order from one incidence to another. -/
def rotationDistance {n : Nat} (i j : Fin n) : Nat :=
  if i.val ≤ j.val then j.val - i.val else n + j.val - i.val

/-- Incidences strictly between the two endpoints in the chosen cyclic order. -/
def rotationOpenArc {n : Nat} (i j k : Fin n) : Prop :=
  0 < rotationDistance i k ∧ rotationDistance i k < rotationDistance i j

/-- The dual neighbours around one face, with the local geometric hypotheses of Lemma 6. -/
structure Rotation (F : Type) (adjacent : F → F → Prop) where
  size : Nat
  neighbour : Fin size → F
  consecutiveDistinct : ∀ i j, rotationDistance i j = 1 → neighbour i ≠ neighbour j
  /-- Two incidences close a digon when their neighbours coincide, or close a
      triangle when those neighbours are adjacent. Off-cycle neighbours leaving
      into opposite sectors are distinct and nonadjacent. -/
  separate :
    ∀ {i j k l : Fin size},
      (neighbour i = neighbour j ∨ adjacent (neighbour i) (neighbour j)) →
      rotationOpenArc i j k → rotationOpenArc j i l →
      (neighbour k ≠ neighbour i ∧ neighbour k ≠ neighbour j) →
      (neighbour l ≠ neighbour i ∧ neighbour l ≠ neighbour j) →
      neighbour k ≠ neighbour l ∧ ¬ adjacent (neighbour k) (neighbour l)

def Rotation.Unique {F : Type} {adjacent : F → F → Prop}
    (r : Rotation F adjacent) (i : Fin r.size) : Prop :=
  ∀ j, r.neighbour j = r.neighbour i → j = i

private theorem rotation_distance_self {n : Nat} (i : Fin n) :
    rotationDistance i i = 0 := by
  simp [rotationDistance]

private theorem rotation_distance_lt {n : Nat} (i j : Fin n) :
    rotationDistance i j < n := by
  have hi := i.isLt
  have hj := j.isLt
  unfold rotationDistance
  split <;> omega

private theorem rotation_distance_injective {n : Nat} (i : Fin n) {j k : Fin n}
    (h : rotationDistance i j = rotationDistance i k) : j = k := by
  have hi := i.isLt
  have hj := j.isLt
  have hk := k.isLt
  apply Fin.ext
  unfold rotationDistance at h
  split at h <;> split at h <;> omega

private theorem rotation_distance_pos {n : Nat} {i j : Fin n} (h : i ≠ j) :
    0 < rotationDistance i j := by
  have hne : rotationDistance i i ≠ rotationDistance i j :=
    fun he => h (rotation_distance_injective i he)
  rw [rotation_distance_self] at hne
  omega

private theorem rotation_distance_reverse {n : Nat} {i j : Fin n} (h : i ≠ j) :
    rotationDistance i j + rotationDistance j i = n := by
  have hi := i.isLt
  have hj := j.isLt
  have hne : i.val ≠ j.val := fun he => h (Fin.ext he)
  unfold rotationDistance
  split <;> split <;> omega

private theorem rotation_distance_of_order {n : Nat} {i j k : Fin n}
    (h : rotationDistance i j ≤ rotationDistance i k) :
    rotationDistance j k = rotationDistance i k - rotationDistance i j := by
  have hi := i.isLt
  have hj := j.isLt
  have hk := k.isLt
  by_cases hij : i.val ≤ j.val <;> by_cases hik : i.val ≤ k.val <;>
    by_cases hjk : j.val ≤ k.val <;>
    simp only [rotationDistance, hij, hik, hjk, if_true, if_false] at h ⊢ <;> omega

private theorem rotation_opposite_arc {n : Nat} {i j k : Fin n}
    (hij : i ≠ j) (hki : k ≠ i) (hkj : k ≠ j) (hout : ¬ rotationOpenArc i j k) :
    rotationOpenArc j i k := by
  have hpos := rotation_distance_pos hki.symm
  have horder : rotationDistance i j ≤ rotationDistance i k := by
    unfold rotationOpenArc at hout
    omega
  have hdist := rotation_distance_of_order horder
  have hsum := rotation_distance_reverse hij
  have hbound := rotation_distance_lt i k
  exact ⟨rotation_distance_pos hkj.symm, by omega⟩

private theorem rotation_inner_coordinate {n : Nat} {i j k p : Fin n}
    (horder : rotationDistance i j < rotationDistance i k) (hp : rotationOpenArc j k p) :
    rotationDistance i j < rotationDistance i p ∧ rotationDistance i p < rotationDistance i k := by
  rcases hp with ⟨hpos, hlt⟩
  rw [rotation_distance_of_order (Nat.le_of_lt horder)] at hlt
  by_cases hpge : rotationDistance i j ≤ rotationDistance i p
  · have hdist := rotation_distance_of_order hpge
    omega
  · have hne : j ≠ p := by
      intro he
      subst p
      exact hpge (Nat.le_refl _)
    have hsum := rotation_distance_reverse hne
    have hdist := rotation_distance_of_order (i := i) (j := p) (k := j) (by omega)
    have hbound := rotation_distance_lt i k
    omega

private theorem rotation_arc_nonempty {n : Nat} {i j : Fin n}
    (hne : i ≠ j) (hnonconsecutive : rotationDistance i j ≠ 1) :
    ∃ p, rotationOpenArc i j p := by
  have hi := i.isLt
  have hpos := rotation_distance_pos hne
  have hlarge : 1 < rotationDistance i j := by omega
  by_cases h : i.val + 1 < n
  · let p : Fin n := ⟨i.val + 1, h⟩
    have hdist : rotationDistance i p = 1 := by simp [rotationDistance, p] <;> omega
    exact ⟨p, by unfold rotationOpenArc; omega⟩
  · have hzerolt : 0 < n := by omega
    let p : Fin n := ⟨0, hzerolt⟩
    have hbound := rotation_distance_lt i j
    have hdist : rotationDistance i p = 1 := by
      have hinonzero : ¬ i.val ≤ 0 := by omega
      simp only [rotationDistance, p, if_neg hinonzero, Nat.add_zero]
      omega
    exact ⟨p, by unfold rotationOpenArc; omega⟩

private theorem rotation_least_witness {P : Nat → Prop} (hex : ∃ n, P n) :
    ∃ n, P n ∧ ∀ m, P m → n ≤ m := by
  classical
  obtain ⟨n, hn⟩ := hex
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h : ∃ m, m < n ∧ P m
    · obtain ⟨m, hm, hpm⟩ := h
      exact ih m hm hpm
    · exact ⟨n, hn, fun m hpm => Nat.le_of_not_gt (fun hm => h ⟨m, hm, hpm⟩)⟩

private theorem Rotation.uniqueOnRepeatedArc {F : Type} {adjacent : F → F → Prop}
    (r : Rotation F adjacent) {i j : Fin r.size}
    (hne : i ≠ j) (heq : r.neighbour i = r.neighbour j) :
    ∃ p, rotationOpenArc i j p ∧ r.Unique p := by
  classical
  -- Minimize the gap among equal pairs in the closed interval from i to j.
  let candidate (gap : Nat) : Prop :=
    ∃ k l : Fin r.size,
      rotationDistance i k < rotationDistance i l ∧
      rotationDistance i l ≤ rotationDistance i j ∧
      r.neighbour k = r.neighbour l ∧ gap = rotationDistance k l
  have hex : ∃ gap, candidate gap := by
    have hlt : rotationDistance i i < rotationDistance i j := by
      rw [rotation_distance_self]
      exact rotation_distance_pos hne
    exact ⟨rotationDistance i j, i, j, hlt, Nat.le_refl _, heq, rfl⟩
  obtain ⟨gap, ⟨k, l, hkl, hlj, hequal, hgap⟩, hmin⟩ := rotation_least_witness hex
  subst gap
  have noShortPair {a b : Fin r.size}
      (ha : rotationDistance i k ≤ rotationDistance i a)
      (hab : rotationDistance i a < rotationDistance i b)
      (hb : rotationDistance i b ≤ rotationDistance i l)
      (hstrict : rotationDistance i k < rotationDistance i a ∨
        rotationDistance i b < rotationDistance i l)
      (he : r.neighbour a = r.neighbour b) : False := by
    have hc : candidate (rotationDistance a b) :=
      ⟨a, b, hab, Nat.le_trans hb hlj, he, rfl⟩
    have hm := hmin _ hc
    rw [rotation_distance_of_order (Nat.le_of_lt hkl),
      rotation_distance_of_order (Nat.le_of_lt hab)] at hm
    omega
  have hkne : k ≠ l := by
    intro he
    subst l
    exact (Nat.lt_irrefl _) hkl
  obtain ⟨p, hp⟩ := rotation_arc_nonempty hkne
    (fun h => r.consecutiveDistinct k l h hequal)
  have hpcoord := rotation_inner_coordinate hkl hp
  have hpouter : rotationOpenArc i j p := ⟨by omega, by omega⟩
  have hpOffK : r.neighbour p ≠ r.neighbour k := by
    intro he
    exact noShortPair (Nat.le_refl _) hpcoord.1 (Nat.le_of_lt hpcoord.2)
      (Or.inr hpcoord.2) he.symm
  have hpOffL : r.neighbour p ≠ r.neighbour l :=
    fun h => hpOffK (h.trans hequal.symm)
  refine ⟨p, hpouter, ?_⟩
  intro q hq
  by_cases hqp : q = p
  · exact hqp
  · exfalso
    by_cases hqin : rotationOpenArc k l q
    · -- Two occurrences inside the interval would give a shorter equal pair.
      have hqcoord := rotation_inner_coordinate hkl hqin
      have hcoordne : rotationDistance i q ≠ rotationDistance i p :=
        fun he => hqp (rotation_distance_injective i he)
      have horder : rotationDistance i q < rotationDistance i p ∨
          rotationDistance i p < rotationDistance i q := by omega
      rcases horder with hlt | hlt
      · exact noShortPair (Nat.le_of_lt hqcoord.1) hlt (Nat.le_of_lt hpcoord.2)
          (Or.inr hpcoord.2) hq
      · exact noShortPair (Nat.le_of_lt hpcoord.1) hlt (Nat.le_of_lt hqcoord.2)
          (Or.inr hqcoord.2) hq.symm
    · -- A second occurrence outside the interval would cross the bounding digon.
      have hqOffK : r.neighbour q ≠ r.neighbour k := fun he => hpOffK (hq.symm.trans he)
      have hqOffL : r.neighbour q ≠ r.neighbour l := fun he => hpOffL (hq.symm.trans he)
      have hqOpp := rotation_opposite_arc hkne
        (fun he => hqOffK (congrArg r.neighbour he))
        (fun he => hqOffL (congrArg r.neighbour he)) hqin
      exact (r.separate (Or.inl hequal) hp hqOpp ⟨hpOffK, hpOffL⟩ ⟨hqOffK, hqOffL⟩).1 hq.symm

/-- Lemma 6. A face with at least four incidences has two nonadjacent neighbours,
    each occurring exactly once in the rotation. -/
theorem Rotation.twoUniqueNonadjacent {F : Type} {adjacent : F → F → Prop}
    (r : Rotation F adjacent) (hlen : 4 ≤ r.size) :
    ∃ i j : Fin r.size,
      r.Unique i ∧ r.Unique j ∧ r.neighbour i ≠ r.neighbour j ∧
      ¬ adjacent (r.neighbour i) (r.neighbour j) := by
  classical
  by_cases hrepeat : ∃ a b : Fin r.size, a ≠ b ∧ r.neighbour a = r.neighbour b
  · obtain ⟨a, b, hab, he⟩ := hrepeat
    obtain ⟨i, hi, hui⟩ := r.uniqueOnRepeatedArc hab he
    obtain ⟨j, hj, huj⟩ := r.uniqueOnRepeatedArc (Ne.symm hab) he.symm
    have hoff (k : Fin r.size) (hu : r.Unique k) :
        r.neighbour k ≠ r.neighbour a ∧ r.neighbour k ≠ r.neighbour b := by
      have ha : r.neighbour k ≠ r.neighbour a := by
        intro hk
        exact hab ((hu a hk.symm).trans (hu b (he.symm.trans hk.symm)).symm)
      exact ⟨ha, fun hk => ha (hk.trans he.symm)⟩
    obtain ⟨hdistinct, hnonadjacent⟩ := r.separate (Or.inl he) hi hj (hoff i hui) (hoff j huj)
    exact ⟨i, j, hui, huj, hdistinct, hnonadjacent⟩
  · have hu (i : Fin r.size) : r.Unique i := by
      intro j he
      by_cases hj : j = i
      · exact hj
      · exact False.elim (hrepeat ⟨j, i, hj, he⟩)
    have hdistinct {i j : Fin r.size} (hne : i ≠ j) :
        r.neighbour i ≠ r.neighbour j :=
      fun he => hne (hu j i he)
    let a : Fin r.size := ⟨0, by omega⟩
    let b : Fin r.size := ⟨1, by omega⟩
    let c : Fin r.size := ⟨2, by omega⟩
    let d : Fin r.size := ⟨3, by omega⟩
    by_cases hadj : adjacent (r.neighbour a) (r.neighbour c)
    · have hbac : rotationOpenArc a c b := by
        simp [rotationOpenArc, rotationDistance, a, b, c]
      have hdca : rotationOpenArc c a d := by
        simp [rotationOpenArc, rotationDistance, a, c, d]
        omega
      have hboff : r.neighbour b ≠ r.neighbour a ∧ r.neighbour b ≠ r.neighbour c :=
        ⟨hdistinct (by simp [Fin.ext_iff, a, b]), hdistinct (by simp [Fin.ext_iff, b, c])⟩
      have hdoff : r.neighbour d ≠ r.neighbour a ∧ r.neighbour d ≠ r.neighbour c :=
        ⟨hdistinct (by simp [Fin.ext_iff, a, d]), hdistinct (by simp [Fin.ext_iff, c, d])⟩
      obtain ⟨hbd, hnonadjacent⟩ := r.separate (Or.inr hadj) hbac hdca hboff hdoff
      exact ⟨b, d, hu b, hu d, hbd, hnonadjacent⟩
    · exact ⟨a, c, hu a, hu c, hdistinct (by simp [Fin.ext_iff, a, c]), hadj⟩

end EvenFaceWave

namespace EvenFaceWave

/-! ## Primal and dual incidence

Edges have their own indices, so parallel primal edges remain distinct.
A face is identified by its index rather than by its length.
-/

structure Map where
  graph : CutGraph
  faceCount : Nat
  length : Fin faceCount → Nat
  sides : graph.Edge → Fin faceCount × Fin faceCount

abbrev Map.Face (G : Map) := Fin G.faceCount

def Map.HasSides (G : Map) (e : G.graph.Edge) (W B : G.Face) : Prop :=
  ((G.sides e).1 = W ∧ (G.sides e).2 = B) ∨
  ((G.sides e).2 = W ∧ (G.sides e).1 = B)

def Map.Adjacent (G : Map) (W B : G.Face) : Prop :=
  ∃ e, G.HasSides e W B

def Map.UniqueInterface (G : Map) (e : G.graph.Edge) (W B : G.Face) : Prop :=
  G.HasSides e W B ∧ ∀ f, G.HasSides f W B → f = e

def Map.DigonFree (G : Map) : Prop :=
  ∀ W, G.length W ≠ 2

def Map.IsTheta (G : Map) : Prop :=
  G.graph.order = 2

def EvenLength (n : Nat) : Prop :=
  n % 2 = 0

def Map.EvenNeighbour (G : Map) (W : G.Face) : Prop :=
  ∃ B e, G.UniqueInterface e W B ∧ EvenLength (G.length B)

theorem Map.otherSide_unique {G : Map} {e : G.graph.Edge} {W B C : G.Face}
    (hB : G.HasSides e W B) (hC : G.HasSides e W C) : B = C := by
  unfold HasSides at hB hC
  rcases hB with ⟨h₁, h₂⟩ | ⟨h₁, h₂⟩ <;>
    rcases hC with ⟨h₃, h₄⟩ | ⟨h₃, h₄⟩
  · exact h₂.symm.trans h₄
  · exact h₂.symm.trans (h₃.trans (h₁.symm.trans h₄))
  · exact h₂.symm.trans (h₃.trans (h₁.symm.trans h₄))
  · exact h₂.symm.trans h₄

/-- Contribution of one selected edge to a cut. -/
noncomputable def Map.cutContribution (G : Map) (S : G.graph.Shore)
    (e : G.graph.Edge) : Nat := by
  classical
  exact if G.graph.Crosses S e then 1 else 0

private theorem Map.cutContribution_eq (G : Map) (S : G.graph.Shore) (e : G.graph.Edge) :
    G.cutContribution S e = (if CutGraph.edgeCrosses G.graph S (G.graph.edges.get e)
      then 1 else 0) := by
  by_cases hc : G.graph.Crosses S e
  · have hb : CutGraph.edgeCrosses G.graph S (G.graph.edges.get e) = true :=
      bne_iff_ne.mpr hc
    simp only [cutContribution, if_pos hc, if_pos hb]
  · have hb : CutGraph.edgeCrosses G.graph S (G.graph.edges.get e) = false := by
      cases h : CutGraph.edgeCrosses G.graph S (G.graph.edges.get e)
      · rfl
      · exact (hc (bne_iff_ne.mp h)).elim
    simp only [cutContribution, if_neg hc, hb, Bool.false_eq_true, if_false]

private theorem Map.cutSize_single (G : Map) (S : G.graph.Shore) (e : G.graph.Edge) :
    G.graph.cutSizeAfter S [e] + G.cutContribution S e = G.graph.cutSize S := by
  have h := G.graph.cutSizeAfter_add_removed S [e] (by simp)
  simp only [List.countP_cons, List.countP_nil, Nat.zero_add] at h
  simpa only [G.cutContribution_eq] using h

private theorem Map.cutSize_double (G : Map) (S : G.graph.Shore) (e f : G.graph.Edge)
    (hne : e ≠ f) : G.graph.cutSizeAfter S [e, f] + G.cutContribution S e +
      G.cutContribution S f = G.graph.cutSize S := by
  have h := G.graph.cutSizeAfter_add_removed S [e, f] (by simp [hne])
  simp only [List.countP_cons, List.countP_nil, Nat.zero_add] at h
  rw [← G.cutContribution_eq S e, ← G.cutContribution_eq S f] at h
  omega

/-- Incidence and embedding facts used from §§1–3 of the manuscript.

The two short-cut fields state the dual cut/cycle correspondence for a
parallel pair and for a triangle through two given dual edges.
Rotation identifies the incidences around a face; its separation fields
are the applications of Jordan separation from Lemma 6.
-/
structure PlaneLaws (G : Map) where
  minOrder : 2 ≤ G.graph.order
  cubic : G.graph.Cubic
  loopless : ∀ e : G.graph.Edge, (G.graph.edges.get e).1 ≠ (G.graph.edges.get e).2
  connectedBridgeless : G.graph.ConnectedBridgelessAfter []
  digonFreeSimple : G.DigonFree → G.graph.Simple
  minLength : ∀ W, 2 ≤ G.length W
  disjointLengths : ∀ B C, B ≠ C → ¬ G.Adjacent B C →
    G.length B + G.length C ≤ G.graph.order
  corners : ∀ v : G.graph.Vertex,
    ∃ (A B C : G.Face) (ab bc ac : G.graph.Edge),
      G.HasSides ab A B ∧ G.graph.Incident v ab ∧
      G.HasSides bc B C ∧ G.graph.Incident v bc ∧
      G.HasSides ac A C ∧ G.graph.Incident v ac
  digonInterface : ∀ D, G.length D = 2 → ∃ B e, G.UniqueInterface e D B
  twoCut_iff_parallel : ∀ {W B e}, G.HasSides e W B →
    (G.graph.InTwoCut e ↔ ∃ f, f ≠ e ∧ G.HasSides f W B)
  threeCut_iff_triangle : ∀ {W B C e f}, G.HasSides e W B → G.HasSides f W C →
    B ≠ C → ((∃ S : G.graph.Shore, G.graph.Proper S ∧ G.graph.cutSize S = 3 ∧
      G.graph.Crosses S e ∧ G.graph.Crosses S f) ↔ G.Adjacent B C)
  rotation : G.Face → Rotation G.Face G.Adjacent
  rotationSize : ∀ W, (rotation W).size = G.length W
  uniqueInRotation : ∀ W (i : Fin (rotation W).size),
    (rotation W).Unique i → ∃ e, G.UniqueInterface e W ((rotation W).neighbour i)

theorem PlaneLaws.cutLower {G : Map} (P : PlaneLaws G) (S : G.graph.Shore)
    (hp : G.graph.Proper S) : 2 ≤ G.graph.cutSize S := by
  have hcount := G.graph.cutSizeAfter_add_removed S [] (by simp)
  have h := (G.graph.connectedBridgelessAfter_iff_cuts (deleted := []) (by simp)).mp
    P.connectedBridgeless S hp
  simp only [List.countP_nil, Nat.add_zero] at hcount
  exact hcount ▸ h

theorem PlaneLaws.thetaShape {G : Map} (P : PlaneLaws G) (h : G.IsTheta) :
    G.graph.edges.length = 3 ∧ ∀ e : G.graph.Edge,
      (((G.graph.edges.get e).1).val = 0 ∧ ((G.graph.edges.get e).2).val = 1) ∨
      (((G.graph.edges.get e).1).val = 1 ∧ ((G.graph.edges.get e).2).val = 0) := by
  change G.graph.order = 2 at h
  have hs := G.graph.handshake P.cubic
  constructor
  · omega
  · intro e
    have hu := (G.graph.edges.get e).1.isLt
    have hv := (G.graph.edges.get e).2.isLt
    have hne : ((G.graph.edges.get e).1).val ≠ ((G.graph.edges.get e).2).val :=
      fun hh => P.loopless e (Fin.ext hh)
    omega

theorem PlaneLaws.unique_iff_noTwoCut {G : Map} (P : PlaneLaws G)
    {W B : G.Face} {e : G.graph.Edge} (he : G.HasSides e W B) :
    G.UniqueInterface e W B ↔ ¬ G.graph.InTwoCut e := by
  constructor
  · intro h hcut
    obtain ⟨f, hne, hf⟩ := (P.twoCut_iff_parallel he).mp hcut
    exact hne (h.2 f hf)
  · intro h
    refine ⟨he, fun f hf => ?_⟩
    exact Classical.byContradiction fun hne =>
      h ((P.twoCut_iff_parallel he).mpr ⟨f, hne, hf⟩)

-- Lemma 4(1), from the proper-cut formulation of Lemma 2.
theorem PlaneLaws.safeSingle_iff_unique {G : Map} (P : PlaneLaws G)
    {W B : G.Face} {e : G.graph.Edge} (he : G.HasSides e W B) :
    G.graph.ConnectedBridgelessAfter [e] ↔ G.UniqueInterface e W B := by
  rw [G.graph.connectedBridgelessAfter_iff_cuts (by simp), P.unique_iff_noTwoCut he]
  constructor
  · intro hs hcut
    obtain ⟨S, hp, hn, hc⟩ := hcut
    have h := hs S hp
    have hsize := G.cutSize_single S e
    simp only [Map.cutContribution, hc, if_true] at hsize
    omega
  · intro hn S hp
    have hmin := P.cutLower S hp
    have hsize := G.cutSize_single S e
    by_cases hc : G.graph.Crosses S e
    · have hne : G.graph.cutSize S ≠ 2 := fun h => hn ⟨S, hp, h, hc⟩
      simp only [Map.cutContribution, hc, if_true] at hsize
      omega
    · simp only [Map.cutContribution, hc, if_false] at hsize
      omega

-- Lemma 4(2): a failing cut has size two or three.
theorem PlaneLaws.safeDouble_iff_unique_nonadjacent {G : Map} (P : PlaneLaws G)
    {W B C : G.Face} {e f : G.graph.Edge}
    (he : G.HasSides e W B) (hf : G.HasSides f W C) (hBC : B ≠ C) :
    G.graph.ConnectedBridgelessAfter [e, f] ↔
      G.UniqueInterface e W B ∧ G.UniqueInterface f W C ∧ ¬ G.Adjacent B C := by
  have hne : e ≠ f := by
    intro heq
    subst f
    exact hBC (Map.otherSide_unique he hf)
  have htriangle := P.threeCut_iff_triangle he hf hBC
  rw [G.graph.connectedBridgelessAfter_iff_cuts (by simp [hne]),
    P.unique_iff_noTwoCut he, P.unique_iff_noTwoCut hf]
  constructor
  · intro hs
    refine ⟨?_, ?_, ?_⟩
    · rintro ⟨S, hp, hn, hc⟩
      have hh := hs S hp
      have hsize := G.cutSize_double S e f hne
      simp only [Map.cutContribution, hc, if_true] at hsize
      omega
    · rintro ⟨S, hp, hn, hc⟩
      have hh := hs S hp
      have hsize := G.cutSize_double S e f hne
      simp only [Map.cutContribution, hc, if_true] at hsize
      omega
    · intro hadj
      obtain ⟨S, hp, hn, hc, hd⟩ := htriangle.mpr hadj
      have hh := hs S hp
      have hsize := G.cutSize_double S e f hne
      simp only [Map.cutContribution, hc, hd, if_true] at hsize
      omega
  · rintro ⟨hce, hcf, hnBC⟩ S hp
    have hmin := P.cutLower S hp
    have hsize := G.cutSize_double S e f hne
    by_cases hc : G.graph.Crosses S e
    · have htwo : G.graph.cutSize S ≠ 2 := fun h => hce ⟨S, hp, h, hc⟩
      by_cases hd : G.graph.Crosses S f
      · have hthree : G.graph.cutSize S ≠ 3 :=
          fun h => hnBC (htriangle.mp ⟨S, hp, h, hc, hd⟩)
        simp only [Map.cutContribution, hc, hd, if_true] at hsize
        omega
      · simp only [Map.cutContribution, hc, hd, if_true, if_false] at hsize
        omega
    · by_cases hd : G.graph.Crosses S f
      · have htwo : G.graph.cutSize S ≠ 2 := fun h => hcf ⟨S, hp, h, hd⟩
        simp only [Map.cutContribution, hc, hd, if_false, if_true] at hsize
        omega
      · simp only [Map.cutContribution, hc, hd, if_false] at hsize
        omega

/-! ## Starting and continuing a wave -/

-- Theorem 5: minimum shore, followed by the parity pigeonhole at a corner.
theorem PlaneLaws.initialInterface {G : Map} (P : PlaneLaws G) (hd : G.DigonFree) :
    ∃ W B e, G.UniqueInterface e W B ∧ G.length W % 2 = G.length B % 2 := by
  obtain ⟨v, hAvoid⟩ := G.graph.existsVertexAvoidingTwoCuts
    (by have := P.minOrder; omega) P.cutLower (G.graph.shoreSize_ge_four P.cubic (P.digonFreeSimple hd))
  obtain ⟨A, B, C, ab, bc, ac, hab, hvab, hbc, hvbc, hac, hvac⟩ := P.corners v
  by_cases hAB : G.length A % 2 = G.length B % 2
  · exact ⟨A, B, ab, (P.unique_iff_noTwoCut hab).mpr (hAvoid ab hvab), hAB⟩
  · by_cases hBC : G.length B % 2 = G.length C % 2
    · exact ⟨B, C, bc, (P.unique_iff_noTwoCut hbc).mpr (hAvoid bc hvbc), hBC⟩
    · have hAC : G.length A % 2 = G.length C % 2 := by omega
      exact ⟨A, C, ac, (P.unique_iff_noTwoCut hac).mpr (hAvoid ac hvac), hAC⟩

-- Lemma 6 applied to the dual incidences of this particular face.
theorem PlaneLaws.twoInterfaces {G : Map} (P : PlaneLaws G) {W : G.Face}
    (h : 4 ≤ G.length W) :
    ∃ B C e f, G.UniqueInterface e W B ∧ G.UniqueInterface f W C ∧
      B ≠ C ∧ ¬ G.Adjacent B C := by
  have hsize : 4 ≤ (P.rotation W).size := by rw [P.rotationSize W]; exact h
  obtain ⟨i, j, hi, hj, hne, hnonadj⟩ := (P.rotation W).twoUniqueNonadjacent hsize
  obtain ⟨e, he⟩ := P.uniqueInRotation W i hi
  obtain ⟨f, hf⟩ := P.uniqueInRotation W j hj
  exact ⟨_, _, e, f, he, hf, hne, hnonadj⟩

/-! ## Suppression and admissible steps

The model ranges over actual maps in the chosen realization. Its relations
are the geometric deletion-and-suppression operations. Their existence
under the proper-cut test and their counts are the inputs from Lemma 3.
-/
structure SuppressionModel {M : Type} (map : M → Map) where
  plane : ∀ g, PlaneLaws (map g)
  single : ∀ (g : M), (map g).Face → (map g).Face → (map g).graph.Edge →
    ∀ (h : M), (map h).Face → Prop
  double : ∀ (g : M), (map g).Face → (map g).Face → (map g).Face →
    (map g).graph.Edge → (map g).graph.Edge → ∀ (h : M), (map h).Face → Prop
  singleExists : ∀ {g W B e}, 2 < (map g).graph.order →
    (map g).UniqueInterface e W B → (map g).graph.ConnectedBridgelessAfter [e] →
    ∃ h F, single g W B e h F
  doubleExists : ∀ {g W B C e f}, 6 ≤ (map g).graph.order →
    (map g).UniqueInterface e W B → (map g).UniqueInterface f W C →
    B ≠ C → ¬ (map g).Adjacent B C → e ≠ f → (map g).graph.ConnectedBridgelessAfter [e, f] →
    ∃ h F, double g W B C e f h F
  singleCounts : ∀ {g W B e h F}, single g W B e h F →
    (map h).graph.order + 2 = (map g).graph.order ∧
    (map h).length F = (map g).length W + (map g).length B - 4
  doubleCounts : ∀ {g W B C e f h F}, double g W B C e f h F →
    (map h).graph.order + 4 = (map g).graph.order ∧
    (map h).length F = (map g).length W + (map g).length B + (map g).length C - 8

inductive State {M : Type} (map : M → Map) where
  | idle (g : M)
  | wave (g : M) (W : (map g).Face) (even : EvenLength ((map g).length W))

def State.mapData {M : Type} {map : M → Map} : State map → Map
  | .idle g => map g
  | .wave g _ _ => map g

/-- The branches of Theorem 8, with evenness recorded in the state. -/
inductive Step {M : Type} {map : M → Map} (R : SuppressionModel map) :
    State map → State map → Prop
  | idleDigon {g h D B e F} :
      (map g).length D = 2 → (map g).UniqueInterface e D B →
      R.single g D B e h F → Step R (.idle g) (.idle h)
  | start {g h W B e F even} :
      (map g).DigonFree → (map g).UniqueInterface e W B →
      (map g).length W % 2 = (map g).length B % 2 →
      R.single g W B e h F → Step R (.idle g) (.wave h F even)
  | activeDigon {g h D B e F even} :
      (map g).length D = 2 → (map g).UniqueInterface e D B →
      R.single g D B e h F → Step R (.wave g D even) (.idle h)
  | continueEven {g h W B e F even even'} :
      4 ≤ (map g).length W → (map g).UniqueInterface e W B →
      EvenLength ((map g).length B) → R.single g W B e h F →
      Step R (.wave g W even) (.wave h F even')
  | continueOdd {g h W B C e f F even even'} :
      4 ≤ (map g).length W →
      (map g).UniqueInterface e W B → (map g).UniqueInterface f W C →
      ¬ EvenLength ((map g).length B) → ¬ EvenLength ((map g).length C) →
      B ≠ C → ¬ (map g).Adjacent B C →
      R.double g W B C e f h F → Step R (.wave g W even) (.wave h F even')

namespace SuppressionModel

variable {M : Type} {map : M → Map} (R : SuppressionModel map)

theorem reduceDigon {g : M} {D : (map g).Face} (ho : 2 < (map g).graph.order)
    (hd : (map g).length D = 2) :
    ∃ B e h F, (map g).UniqueInterface e D B ∧ R.single g D B e h F := by
  let P := R.plane g
  obtain ⟨B, e, he⟩ := P.digonInterface D hd
  obtain ⟨h, F, hmove⟩ := R.singleExists ho he ((P.safeSingle_iff_unique he.1).mpr he)
  exact ⟨B, e, h, F, he, hmove⟩

-- Theorem 7: selected mergers preserve the evenness of the active face.
theorem continueWave (g : M) (W : (map g).Face) (even : EvenLength ((map g).length W))
    (hW : 4 ≤ (map g).length W) :
    ∃ (g' : M) (F : (map g').Face) (even' : EvenLength ((map g').length F)),
      Step R (.wave g W even) (.wave g' F even') := by
  let P := R.plane g
  obtain ⟨B, C, e, f, he, hf, hBC, hnonadj⟩ := P.twoInterfaces hW
  have hminB := P.minLength B
  have hminC := P.minLength C
  have hbound := P.disjointLengths B C hBC hnonadj
  by_cases h : (map g).EvenNeighbour W
  · obtain ⟨A, a, ha, hA⟩ := h
    have ho : 2 < (map g).graph.order := by omega
    obtain ⟨g', F, hmove⟩ := R.singleExists ho ha ((P.safeSingle_iff_unique ha.1).mpr ha)
    have hlen := (R.singleCounts hmove).2
    have hminA := P.minLength A
    have heven : EvenLength ((map g').length F) := by
      unfold EvenLength at even hA ⊢
      omega
    exact ⟨g', F, heven, .continueEven hW ha hA hmove⟩
  · have hB : ¬ EvenLength ((map g).length B) := fun hB => h ⟨B, e, he, hB⟩
    have hC : ¬ EvenLength ((map g).length C) := fun hC => h ⟨C, f, hf, hC⟩
    have ho : 6 ≤ (map g).graph.order := by
      unfold EvenLength at hB hC
      omega
    have hne : e ≠ f := by
      intro heq
      subst f
      exact hBC (Map.otherSide_unique he.1 hf.1)
    have hsafe := (P.safeDouble_iff_unique_nonadjacent he.1 hf.1 hBC).mpr
      ⟨he, hf, hnonadj⟩
    obtain ⟨g', F, hmove⟩ := R.doubleExists ho he hf hBC hnonadj hne hsafe
    have hlen := (R.doubleCounts hmove).2
    have heven : EvenLength ((map g').length F) := by
      unfold EvenLength at even hB hC ⊢
      omega
    exact ⟨g', F, heven, .continueOdd hW he hf hB hC hBC hnonadj hmove⟩

include R in
theorem stateMinOrder (s : State map) : 2 ≤ s.mapData.graph.order := by
  cases s with
  | idle g => exact (R.plane g).minOrder
  | wave g W even => exact (R.plane g).minOrder

/-- Every admissible move removes two or four vertices. -/
theorem stepOrder {s t : State map} (h : Step R s t) :
    t.mapData.graph.order + 2 = s.mapData.graph.order ∨
    t.mapData.graph.order + 4 = s.mapData.graph.order := by
  cases h with
  | idleDigon _ _ hm => exact Or.inl (R.singleCounts hm).1
  | start _ _ _ hm => exact Or.inl (R.singleCounts hm).1
  | activeDigon _ _ hm => exact Or.inl (R.singleCounts hm).1
  | continueEven _ _ _ hm => exact Or.inl (R.singleCounts hm).1
  | continueOdd _ _ _ _ _ _ _ hm => exact Or.inr (R.doubleCounts hm).1

theorem noStepFromTheta {s t : State map} (ht : s.mapData.IsTheta) :
    ¬ Step R s t := by
  intro h
  change s.mapData.graph.order = 2 at ht
  have hmin := R.stateMinOrder t
  rcases R.stepOrder h with h | h <;> omega

/-- A nonterminal state has one of the moves listed in Theorem 8. -/
theorem progress (s : State map) (hnt : ¬ s.mapData.IsTheta) : ∃ t, Step R s t := by
  cases s with
  | idle g =>
    let P := R.plane g
    change (map g).graph.order ≠ 2 at hnt
    have hmin := P.minOrder
    have ho : 2 < (map g).graph.order := by omega
    by_cases hd : (map g).DigonFree
    · obtain ⟨W, B, e, he, hparity⟩ := P.initialInterface hd
      obtain ⟨h, F, hm⟩ := R.singleExists ho he ((P.safeSingle_iff_unique he.1).mpr he)
      have hlen := (R.singleCounts hm).2
      have hW := P.minLength W
      have hB := P.minLength B
      have heven : EvenLength ((map h).length F) := by
        unfold EvenLength
        omega
      exact ⟨.wave h F heven, .start hd he hparity hm⟩
    · have hd' : ∃ D, (map g).length D = 2 := by
        classical
        simpa [Map.DigonFree] using hd
      obtain ⟨D, hD⟩ := hd'
      obtain ⟨B, e, h, F, he, hm⟩ := R.reduceDigon ho hD
      exact ⟨.idle h, .idleDigon hD he hm⟩
  | wave g W even =>
    let P := R.plane g
    change (map g).graph.order ≠ 2 at hnt
    have hmin := P.minOrder
    have ho : 2 < (map g).graph.order := by omega
    by_cases hd : (map g).length W = 2
    · obtain ⟨B, e, h, F, he, hm⟩ := R.reduceDigon ho hd
      exact ⟨.idle h, .activeDigon hd he hm⟩
    · have hW := P.minLength W
      have hev : (map g).length W % 2 = 0 := even
      obtain ⟨g', F, even', hm⟩ := R.continueWave g W even (by omega)
      exact ⟨.wave g' F even', hm⟩

end SuppressionModel

/-! ## Termination and the bound on the number of moves -/

inductive Trace {M : Type} {map : M → Map} (R : SuppressionModel map) :
    State map → Nat → State map → Prop
  | nil (s) : Trace R s 0 s
  | cons {s t u n} : Step R s t → Trace R t n u → Trace R s (n + 1) u

namespace SuppressionModel

variable {M : Type} {map : M → Map} (R : SuppressionModel map)

theorem traceOrder {s t : State map} {n : Nat} (h : Trace R s n t) :
    t.mapData.graph.order + 2 * n ≤ s.mapData.graph.order := by
  induction h with
  | nil => simp
  | cons hs _ ih =>
    rcases R.stepOrder hs with h | h <;> omega

theorem traceBound {s t : State map} {n : Nat} (h : Trace R s n t) :
    n ≤ (s.mapData.graph.order - 2) / 2 := by
  have hdrop := R.traceOrder h
  have hmin := R.stateMinOrder t
  omega

theorem reachesThetaFrom (s : State map) :
    ∃ n t, Trace R s n t ∧ t.mapData.IsTheta := by
  by_cases ht : s.mapData.IsTheta
  · exact ⟨0, s, .nil s, ht⟩
  · obtain ⟨u, hstep⟩ := R.progress s ht
    obtain ⟨n, t, htrace, htheta⟩ := reachesThetaFrom u
    exact ⟨n + 1, t, .cons hstep htrace, htheta⟩
termination_by s.mapData.graph.order
decreasing_by
  rcases R.stepOrder hstep with h | h <;> omega

/-- Theorem 8, including the upper bound stated in the manuscript. -/
theorem reductionToTheta (g : M) :
    ∃ n t, Trace R (.idle g) n t ∧ t.mapData.IsTheta ∧
      n ≤ ((map g).graph.order - 2) / 2 := by
  obtain ⟨n, t, htrace, htheta⟩ := R.reachesThetaFrom (.idle g)
  exact ⟨n, t, htrace, htheta, R.traceBound htrace⟩

/-- Every maximal run ends at Theta, whatever choices were made. -/
theorem maximalRunEndsTheta {s t : State map} {n : Nat} (_ : Trace R s n t)
    (maximal : ∀ u, ¬ Step R t u) : t.mapData.IsTheta := by
  apply Classical.byContradiction
  intro h
  obtain ⟨u, hstep⟩ := R.progress t h
  exact maximal u hstep

theorem noInfiniteRun (run : Nat → State map) :
    ¬ (∀ i, Step R (run i) (run (i + 1))) := by
  intro hstep
  have prefixTrace : ∀ n i, Trace R (run i) n (run (i + n)) := by
    intro n
    induction n with
    | zero => intro i; simpa using Trace.nil (R := R) (run i)
    | succ n ih =>
      intro i
      simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using
        (Trace.cons (hstep i) (ih (i + 1)))
  have hb := R.traceBound (prefixTrace ((run 0).mapData.graph.order + 1) 0)
  omega

end SuppressionModel
end EvenFaceWave
