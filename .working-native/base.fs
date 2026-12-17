FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");
import(path : "onshape/std/routingCurve.fs", version : "3149.0");
Wire::import(path : "3599036701247d65f0106997/9ec1ee8cde61123f8ffa66b4/90442c40b60ae694e2729d1f", version : "2a80d4f7baaf2c1399d36cfa");
Ties::import(path : "fc5db74eddaa1e983b4ce8fd", version : "c86a3de5238cc80013d11728");

// Millimeters at the machine origin. Every row carries ID, OD, color, label,
// followed by the Routing Curve controls [X, Y, Z, local radius].
function xyz(p is array)
{
    return vector(p[0], p[1], p[2]) * millimeter;
}

function mark(context is Context, body is Query, label is string, paint)
{
    setProperty(context, {"entities" : body, "propertyType" : PropertyType.NAME, "value" : label});
    if (paint != undefined)
        setProperty(context, {"entities" : body, "propertyType" : PropertyType.APPEARANCE, "value" : paint});
}

function makePath(context is Context, id is Id, row is array, definition is map)
{
    var data = row[4];
    var diameter = row[1];
    for (var adjust in definition.edits)
    {
        if (toUpper(adjust.wire) != row[0])
            continue;
        if (adjust.node >= size(data) - 1 || adjust.node < 1)
            throw regenError(row[0] ~ " requires an interior point from 1 to " ~ (size(data) - 2));
        data[adjust.node][0] += adjust.dx / millimeter;
        data[adjust.node][1] += adjust.dy / millimeter;
        data[adjust.node][2] += adjust.dz / millimeter;
        if (adjust.radius > 0 * millimeter)
            data[adjust.node][3] = adjust.radius / millimeter;
    }
    var pts = [];
    for (var j, p in data)
    {
        pts = append(pts, {"rotationMatrix" : identityMatrix(3), "index" : j, "referenceType" : ReferenceType.ORIGIN,
            "dx" : p[0] * millimeter, "dy" : p[1] * millimeter, "dz" : p[2] * millimeter,
            "overrideBendRadius" : true, "pointBendRadius" : p[3] * millimeter,
            "hasDerivative" : false, "arrayAdded" : false});
    }
    const curveId = id + "routing";
    routingCurve(context, curveId, {"curveType" : RoutingCurveType.POLYLINE,
        "inputType" : InputType.VERTEX, "points" : pts, "pointIndex" : 0, "curveLength" : 0 * millimeter,
        "step" : CurveStep.POINTS, "isPeriodic" : false, "bendRadius" : 0 * millimeter,
        "curveBaseCSys" : qNothing(), "inputVertices" : qNothing(), "showCSys" : false,
        "keepPoints" : false, "addPointOnAxisDrag" : false, "preselectedEntities" : qNothing()});
    const guide = qBodyType(qCreatedBy(curveId, EntityType.BODY), BodyType.WIRE);
    const edges = qOwnedByBody(guide, EntityType.EDGE);
    if (isQueryEmpty(context, edges))
        throw regenError("Check bends on " ~ row[0]);
    const length = evLength(context, {"entities" : edges});
    const label = row[0] ~ "  " ~ row[3];
    const sweepId = id + "wire";
    if (!definition.centers)
    {
        const working = new box(Wire::getRoute(context, sweepId));
        const paths = qUnion([qClosestTo(edges, xyz(data[0])), edges]);
        const drawn = Wire::sweepRoute(context, sweepId, "", working, diameter * millimeter, {"color" : row[2]}, paths);
        working[].trash.empty();
        const body = qBodyType(qCreatedBy(sweepId, EntityType.BODY), BodyType.SOLID);
        if (size(evaluateQuery(context,body)) != 1)
            throw regenError("Check sweep on " ~ row[0]);
        mark(context, body, label, undefined);
        if (row[2] == "#37B538")
        {
            for (var i, f in evaluateQuery(context, drawn.diameters))
            {
                if (i % 4 == 1)
                    setProperty(context, {"entities" : f, "propertyType" : PropertyType.APPEARANCE, "value" : color(1,0.91,0.06)});
            }
        }
        setAttribute(context, {"entities" : body, "name" : "R2wire", "attribute" : {"name" : label, "length" : length, "od" : diameter * millimeter, "code" : row[2]}});
        opDeleteBodies(context,id + "removePath",{"entities" : guide});
    }
    else
        mark(context, guide, label, undefined);
}

predicate cableOptions(definition is map)
{
    annotation { "Name" : "Centerlines only", "Default" : false }
    definition.centers is boolean;
    annotation { "Name" : "Waypoint adjustments", "Item name" : "Change", "Item label template" : "#wire point #node" }
    definition.edits is array;
    for (var adjust in definition.edits)
    {
        annotation { "Name" : "Wire ID" }
        adjust.wire is string;
        annotation { "Name" : "Interior point" }
        isInteger(adjust.node, { (unitless) : [1,1,100] } as IntegerBoundSpec);
        annotation { "Name" : "X offset" }
        isLength(adjust.dx, ZERO_DEFAULT_LENGTH_BOUNDS);
        annotation { "Name" : "Y offset" }
        isLength(adjust.dy, ZERO_DEFAULT_LENGTH_BOUNDS);
        annotation { "Name" : "Z offset" }
        isLength(adjust.dz, ZERO_DEFAULT_LENGTH_BOUNDS);
        annotation { "Name" : "Bend radius", "Description" : "Zero keeps the existing radius" }
        isLength(adjust.radius, NONNEGATIVE_ZERO_DEFAULT_LENGTH_BOUNDS);
    }
}

function circuit(context is Context, id is Id, definition is map, rows is array)
{
    for (var adj in definition.edits)
    {
        var ok = false;
        for (var r in rows)
            if (toUpper(adj.wire) == r[0])
                ok = true;
        if (!ok)
            throw regenError("Choose a wire ID from this circuit");
    }
    for (var row in rows)
        makePath(context, id + row[0], row, definition);
}
